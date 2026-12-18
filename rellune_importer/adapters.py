from __future__ import annotations

import hashlib
import json
from abc import ABC, abstractmethod
from datetime import datetime, timezone
from typing import Any, Iterator

from .models import ContentPart, Conversation, Message, Provenance


def _text(value: Any) -> str | None:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        pieces = [_text(item) for item in value]
        return "".join(piece for piece in pieces if piece is not None)
    if isinstance(value, dict):
        for key in ("text", "content", "parts", "value"):
            if key in value:
                result = _text(value[key])
                if result is not None:
                    return result
    return None


def _source_id(record: dict[str, Any]) -> str | None:
    for key in ("id", "conversation_id", "uuid", "message_id"):
        value = record.get(key)
        if value is not None:
            return str(value)
    return None


def _chatgpt_part_kind(part: dict[str, Any], content_type: str | None) -> str:
    part_type = str(part.get("content_type") or part.get("type") or content_type or "").lower()
    mime_type = str(part.get("mime_type") or part.get("mimeType") or "").lower()
    if part_type in {"image_asset_pointer", "image_pointer", "image"} or mime_type.startswith("image/"):
        return "image"
    if part_type in {"asset_pointer", "file", "file_pointer", "attachment"} or any(
        key in part for key in ("asset_pointer", "asset_id", "file_id", "attachment_id")
    ):
        return "file"
    if part_type in {"code", "code_block"}:
        return "code"
    if part_type in {"link", "url"} or "url" in part:
        return "link"
    if "text" in part or part_type in {"text", "multimodal_text", "output_text"}:
        return "text"
    return "unknown"


def _chatgpt_pointer(part: dict[str, Any]) -> str | None:
    for key in ("asset_pointer", "asset_id", "file_id", "file_uuid", "attachment_id"):
        value = part.get(key)
        if value is not None:
            return str(value)
    return None


class Adapter(ABC):
    provider: str
    version = "0.1"

    @abstractmethod
    def parse(self, document: Any, *, run_id: str, fingerprint: str) -> Iterator[tuple[Conversation, Provenance]]:
        raise NotImplementedError

    def _provenance(self, run_id: str, fingerprint: str, source_record: str, warnings: list[str]) -> Provenance:
        return Provenance(self.provider, run_id, fingerprint, source_record, warnings, captured_at=datetime.now(timezone.utc).isoformat())

    @staticmethod
    def _parts(value: Any, warnings: list[str]) -> list[ContentPart]:
        if isinstance(value, str):
            return [ContentPart("text", value)]
        text = _text(value)
        if text is not None:
            if not isinstance(value, str):
                warnings.append("message content was normalized from a structured value")
            return [ContentPart("text", text, preservation={"original_type": type(value).__name__})]
        warnings.append("unsupported message content preserved as unknown")
        return [ContentPart("unknown", value, preservation={"reason": "unsupported-content"})]

    def _message(self, record: dict[str, Any], conversation_id: str, order: int, run_id: str, fingerprint: str, source_record: str, *, content_parts: list[ContentPart] | None = None, content_warnings: list[str] | None = None) -> tuple[Message, Provenance]:
        warnings: list[str] = []
        if content_warnings:
            warnings.extend(content_warnings)
        raw_role = str(record.get("role") or record.get("author", {}).get("role") or "unknown")
        role = raw_role if raw_role in {"user", "assistant", "system", "tool"} else "unknown"
        if role == "unknown":
            warnings.append(f"unmapped message role preserved: {raw_role}")
        source_id = _source_id(record)
        message_id = hashlib.sha256(f"{conversation_id}|{source_id or order}|{raw_role}|{json.dumps(record, sort_keys=True, default=str)}".encode()).hexdigest()[:24]
        provenance = self._provenance(run_id, fingerprint, source_record, warnings)
        normalized_parts = content_parts if content_parts is not None else self._parts(record.get("content", record.get("text")), warnings)
        message = Message(message_id, conversation_id, role, order, normalized_parts, source_id=source_id, created_at=record.get("create_time") or record.get("created_at"), updated_at=record.get("update_time") or record.get("updated_at"), parent_message_id=record.get("parent_id") or record.get("parent_message_id"), source_role=raw_role if role == "unknown" else None, extensions={"source": record} if warnings else {}, provenance_id=provenance.source_record)
        return message, provenance

    @staticmethod
    def _chatgpt_parts(content: Any, warnings: list[str]) -> list[ContentPart]:
        """Normalize ChatGPT content without flattening non-text parts."""
        if isinstance(content, str):
            return [ContentPart("text", content)]
        if not isinstance(content, dict):
            return Adapter._parts(content, warnings)

        content_type = str(content.get("content_type") or content.get("type") or "") or None
        raw_parts = content.get("parts")
        if raw_parts is None:
            raw_parts = [content]
        elif not isinstance(raw_parts, list):
            raw_parts = [raw_parts]

        normalized: list[ContentPart] = []
        for index, raw_part in enumerate(raw_parts):
            if isinstance(raw_part, str):
                normalized.append(ContentPart("text", raw_part, source_metadata={"part_index": index, "content_type": content_type}))
                continue
            if not isinstance(raw_part, dict):
                warnings.append(f"unsupported ChatGPT content part preserved at index {index}")
                normalized.append(ContentPart("unknown", raw_part, preservation={"part_index": index, "reason": "non-object-part"}))
                continue

            kind = _chatgpt_part_kind(raw_part, content_type)
            pointer = _chatgpt_pointer(raw_part)
            text = raw_part.get("text")
            value: Any = text if kind == "text" and isinstance(text, str) else raw_part
            metadata = {
                "part_index": index,
                "content_type": content_type,
                "part_type": raw_part.get("content_type") or raw_part.get("type"),
                "asset_pointer": pointer,
                "mime_type": raw_part.get("mime_type") or raw_part.get("mimeType"),
            }
            metadata = {key: value for key, value in metadata.items() if value is not None}
            preservation = {"raw_part": raw_part}
            if kind == "unknown":
                warnings.append(f"unsupported ChatGPT content type preserved: {raw_part.get('content_type') or raw_part.get('type') or 'unknown'}")
            normalized.append(ContentPart(kind, value, source_metadata=metadata, preservation=preservation))
        return normalized or [ContentPart("unknown", content, preservation={"reason": "empty-content-parts"})]


class ChatGPTAdapter(Adapter):
    provider = "chatgpt"

    def parse(self, document: Any, *, run_id: str, fingerprint: str) -> Iterator[tuple[Conversation, Provenance]]:
        export_datasets: dict[str, Any] = {}
        if isinstance(document, list):
            records = document
        elif isinstance(document, dict) and isinstance(document.get("conversations"), list):
            records = document["conversations"]
            export_datasets = {key: value for key, value in document.items() if key != "conversations"}
        else:
            raise ValueError("ChatGPT export must be a conversations array or an export envelope with conversations")

        for index, record in enumerate(records):
            if not isinstance(record, dict):
                continue
            source_id = _source_id(record)
            local_id = hashlib.sha256(f"chatgpt|{source_id or index}".encode()).hexdigest()[:24]
            warnings: list[str] = []
            provenance = self._provenance(run_id, fingerprint, f"conversations[{index}]", warnings)
            messages: list[Message] = []
            graph_nodes: list[dict[str, Any]] = []
            mapping = record.get("mapping")
            if isinstance(mapping, dict):
                def node_time(item: tuple[str, Any]) -> tuple[Any, str]:
                    node = item[1] if isinstance(item[1], dict) else {}
                    message = node.get("message") if isinstance(node.get("message"), dict) else {}
                    timestamp = message.get("create_time")
                    return (timestamp is None, str(timestamp or ""), item[0])

                nodes = sorted(mapping.items(), key=node_time)
                local_by_source: dict[str, str] = {}
                for order, (node_id, node) in enumerate(nodes):
                    raw = node.get("message") if isinstance(node, dict) else None
                    raw_dict = dict(raw) if isinstance(raw, dict) else None
                    parent_source = None
                    if raw_dict is not None:
                        parent_source = raw_dict.get("parent") or raw_dict.get("parent_id")
                    if parent_source is None and isinstance(node, dict):
                        parent_source = node.get("parent") or node.get("parent_id")
                    if raw_dict is not None:
                        raw_dict["id"] = raw_dict.get("id") or node_id
                        raw_dict["parent_id"] = parent_source
                        content_warnings: list[str] = []
                        content_parts = self._chatgpt_parts(raw_dict.get("content", raw_dict.get("text")), content_warnings)
                        message, message_provenance = self._message(raw_dict, local_id, order, run_id, fingerprint, f"conversations[{index}].mapping[{node_id}]", content_parts=content_parts, content_warnings=content_warnings)
                        content = raw_dict.get("content")
                        message.extensions = {
                            "source": raw_dict,
                            "chatgpt": {
                                "mapping_node_id": node_id,
                                "source_parent_id": parent_source,
                                "content_metadata": {key: value for key, value in content.items() if key != "parts"} if isinstance(content, dict) else {},
                            },
                        }
                        warnings.extend(message_provenance.mapping_warnings)
                        messages.append(message)
                        local_by_source[str(node_id)] = message.local_id
                        if message.source_id:
                            local_by_source[str(message.source_id)] = message.local_id

                    explicit_children = []
                    if isinstance(node, dict) and isinstance(node.get("children"), list):
                        explicit_children = [str(child) for child in node["children"]]
                    graph_nodes.append({
                        "node_id": str(node_id),
                        "message_id": str(raw_dict.get("id")) if raw_dict is not None and raw_dict.get("id") is not None else None,
                        "parent_id": str(parent_source) if parent_source is not None else None,
                        "children": explicit_children,
                        "has_message": raw_dict is not None,
                        "root_sentinel": str(parent_source) if parent_source in {"client-created-root", "server-created-root", "root"} else None,
                    })

                for message in messages:
                    source_parent = message.extensions.get("chatgpt", {}).get("source_parent_id")
                    if source_parent is None or str(source_parent) in {"client-created-root", "server-created-root", "root"}:
                        message.parent_message_id = None
                    else:
                        message.parent_message_id = local_by_source.get(str(source_parent))
                        if message.parent_message_id is None:
                            warnings.append(f"unresolved ChatGPT parent preserved: {source_parent}")
                            message.extensions["chatgpt"]["unresolved_parent_id"] = source_parent

                graph_by_parent: dict[str, list[str]] = {}
                for graph_node in graph_nodes:
                    parent_id = graph_node["parent_id"]
                    if parent_id is not None:
                        graph_by_parent.setdefault(parent_id, []).append(graph_node["node_id"])
                for graph_node in graph_nodes:
                    graph_node["inferred_children"] = graph_by_parent.get(graph_node["node_id"], [])
            elif isinstance(record.get("messages"), list):
                for order, raw in enumerate(record["messages"]):
                    if isinstance(raw, dict):
                        content_warnings: list[str] = []
                        content_parts = self._virtual_parts(raw.get("parts", raw.get("content", raw.get("text"))), content_warnings)
                        message, message_provenance = self._message(
                            raw, local_id, order, run_id, fingerprint,
                            f"conversations[{index}].messages[{order}]",
                            content_parts=content_parts, content_warnings=content_warnings,
                        )
                        warnings.extend(message_provenance.mapping_warnings)
                        messages.append(message)
            else:
                warnings.append("conversation has no supported mapping or messages collection")
            conversation_extensions = {
                "source": {k: v for k, v in record.items() if k not in {"mapping", "messages"}},
                "chatgpt": {
                    "mapping_graph": graph_nodes,
                    "root_sentinels": sorted({node["root_sentinel"] for node in graph_nodes if node["root_sentinel"]}),
                    "message_node_count": len(graph_nodes),
                },
            }
            if export_datasets:
                conversation_extensions["export_datasets"] = {
                    key: value for key, value in export_datasets.items() if key in {"library_files", "export_manifest", "sites_export_manifest", "conversation_asset_file_names", "file_inventory"}
                }
            yield Conversation(local_id, "local-account", self.provider, record.get("title"), source_id, record.get("create_time") or record.get("created_at"), record.get("update_time") or record.get("updated_at"), messages, extensions=conversation_extensions, provenance_id=provenance.source_record), provenance


class ReferenceFixtureAdapter(Adapter):
    """Provider-neutral reference adapter for development and regression tests.

    The reference format is intentionally independent from provider adapters.
    It accepts a small generic graph/message fixture so service-layer tests do
    not inherit any provider's export assumptions.
    """

    provider = "virtual"
    version = "0.1-virtual"

    def parse(self, document: Any, *, run_id: str, fingerprint: str) -> Iterator[tuple[Conversation, Provenance]]:
        records = document.get("conversations", document) if isinstance(document, dict) else document
        if not isinstance(records, list):
            raise ValueError("Virtual export must be a JSON array or an object with conversations")

        for index, record in enumerate(records):
            if not isinstance(record, dict):
                continue
            source_id = _source_id(record)
            local_id = hashlib.sha256(f"virtual|{source_id or index}".encode()).hexdigest()[:24]
            warnings: list[str] = []
            provenance = self._provenance(run_id, fingerprint, f"conversations[{index}]", warnings)
            messages: list[Message] = []
            graph_nodes: list[dict[str, Any]] = []
            graph = record.get("graph")
            if isinstance(graph, list):
                local_by_source: dict[str, str] = {}
                for order, node in enumerate(graph):
                    if not isinstance(node, dict):
                        warnings.append(f"unsupported virtual graph node preserved at index {order}")
                        continue
                    raw = node.get("message") if isinstance(node.get("message"), dict) else None
                    parent_source = node.get("parent_id")
                    node_id = str(node.get("id") or order)
                    if raw is not None:
                        raw_dict = dict(raw)
                        raw_dict["id"] = raw_dict.get("id") or node_id
                        raw_dict["parent_id"] = raw_dict.get("parent_id", parent_source)
                        content_warnings: list[str] = []
                        content_parts = self._virtual_parts(raw_dict.get("parts", raw_dict.get("content", raw_dict.get("text"))), content_warnings)
                        message, message_provenance = self._message(
                            raw_dict, local_id, order, run_id, fingerprint,
                            f"conversations[{index}].graph[{node_id}]",
                            content_parts=content_parts, content_warnings=content_warnings,
                        )
                        message.extensions = {"source": raw_dict, "virtual": {"graph_node_id": node_id, "source_parent_id": parent_source}}
                        warnings.extend(message_provenance.mapping_warnings)
                        messages.append(message)
                        local_by_source[node_id] = message.local_id
                        if message.source_id:
                            local_by_source[str(message.source_id)] = message.local_id
                    graph_nodes.append({
                        "node_id": node_id,
                        "message_id": str(raw.get("id")) if raw is not None and raw.get("id") is not None else None,
                        "parent_id": str(parent_source) if parent_source is not None else None,
                        "children": [str(child) for child in node.get("children", [])] if isinstance(node.get("children"), list) else [],
                        "has_message": raw is not None,
                    })
                for message in messages:
                    parent_source = message.extensions.get("virtual", {}).get("source_parent_id")
                    message.parent_message_id = local_by_source.get(str(parent_source)) if parent_source is not None else None
                    if parent_source is not None and message.parent_message_id is None:
                        warnings.append(f"unresolved virtual parent preserved: {parent_source}")
                        message.extensions["virtual"]["unresolved_parent_id"] = parent_source
            elif isinstance(record.get("messages"), list):
                for order, raw in enumerate(record["messages"]):
                    if isinstance(raw, dict):
                        content_warnings: list[str] = []
                        content_parts = self._virtual_parts(raw.get("parts", raw.get("content", raw.get("text"))), content_warnings)
                        message, message_provenance = self._message(
                            raw, local_id, order, run_id, fingerprint,
                            f"conversations[{index}].messages[{order}]",
                            content_parts=content_parts, content_warnings=content_warnings,
                        )
                        warnings.extend(message_provenance.mapping_warnings)
                        messages.append(message)
            else:
                warnings.append("conversation has no supported graph or messages collection")

            conversation_extensions: dict[str, Any] = {
                "source": {key: value for key, value in record.items() if key not in {"graph", "messages"}},
                "virtual": {"graph": graph_nodes, "contract": "provider-neutral-reference-v1"},
            }
            if isinstance(document, dict):
                conversation_extensions["export_datasets"] = {
                    key: value for key, value in document.items() if key != "conversations"
                }
            yield Conversation(
                local_id, "local-account", self.provider,
                record.get("title"), source_id,
                record.get("created_at"), record.get("updated_at"), messages,
                extensions=conversation_extensions, provenance_id=provenance.source_record,
            ), provenance

    @staticmethod
    def _virtual_parts(value: Any, warnings: list[str]) -> list[ContentPart]:
        if isinstance(value, str):
            return [ContentPart("text", value)]
        if not isinstance(value, list):
            return Adapter._parts(value, warnings)
        normalized: list[ContentPart] = []
        for index, part in enumerate(value):
            if isinstance(part, str):
                normalized.append(ContentPart("text", part, source_metadata={"part_index": index}))
                continue
            if not isinstance(part, dict):
                warnings.append(f"unsupported virtual content part preserved at index {index}")
                normalized.append(ContentPart("unknown", part, preservation={"part_index": index}))
                continue
            kind = str(part.get("kind") or "unknown")
            if kind not in {"text", "image", "file", "link", "code", "unknown"}:
                warnings.append(f"unsupported virtual content kind preserved: {kind}")
                kind = "unknown"
            value = part.get("value", part.get("text", part.get("content", part)))
            normalized.append(ContentPart(kind, value, source_metadata={"part_index": index}, preservation={"raw_part": part}))
        return normalized or [ContentPart("unknown", value, preservation={"reason": "empty-parts"})]


# Backward-compatible name for callers that adopted the original development
# terminology. The reference fixture is not a real external provider.
VirtualProviderAdapter = ReferenceFixtureAdapter


class GrokAdapter(Adapter):
    provider = "grok"

    def parse(self, document: Any, *, run_id: str, fingerprint: str) -> Iterator[Conversation]:
        records = document.get("conversations", document) if isinstance(document, dict) else document
        if not isinstance(records, list):
            raise ValueError("Grok export must be a JSON array or an object with conversations")
        for index, record in enumerate(records):
            if not isinstance(record, dict):
                continue
            source_id = _source_id(record)
            local_id = hashlib.sha256(f"grok|{source_id or index}".encode()).hexdigest()[:24]
            warnings: list[str] = []
            provenance = self._provenance(run_id, fingerprint, f"conversations[{index}]", warnings)
            raw_messages = record.get("messages") or record.get("turns") or []
            if not isinstance(raw_messages, list):
                raise ValueError(f"Grok conversation {index} messages must be an array")
            messages = []
            for order, raw in enumerate(raw_messages):
                if isinstance(raw, dict):
                    message, message_provenance = self._message(raw, local_id, order, run_id, fingerprint, f"conversations[{index}].messages[{order}]")
                    warnings.extend(message_provenance.mapping_warnings)
                    messages.append(message)
            yield Conversation(local_id, "local-account", self.provider, record.get("title") or record.get("name"), source_id, record.get("created_at"), record.get("updated_at"), messages, extensions={"source": {k: v for k, v in record.items() if k not in {"messages", "turns"}}}, provenance_id=provenance.source_record), provenance

