from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict
from pathlib import Path
from typing import Any

from .pipeline import ImportPipeline
from .persistence import SQLiteRepository
from .search import SearchService
from .organization import OrganizationService
from .exporting import export_json
from .backup import ArchiveBackupService


def _read_json(path: str) -> Any:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _file_inventory(root: Path) -> list[dict[str, Any]]:
    """Hash every regular file in an export directory without logging content."""
    resolved_root = root.resolve()
    inventory: list[dict[str, Any]] = []
    for candidate in sorted(root.rglob("*")):
        if not candidate.is_file():
            continue
        if candidate.is_symlink():
            raise ValueError(f"Export directory contains unsupported symlink: {candidate.name}")
        resolved_candidate = candidate.resolve()
        try:
            relative = resolved_candidate.relative_to(resolved_root).as_posix()
        except ValueError as error:
            raise ValueError("Export directory contains a path outside its root") from error
        digest = hashlib.sha256()
        size = 0
        with candidate.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                digest.update(chunk)
                size += len(chunk)
        inventory.append({"path": relative, "size_bytes": size, "sha256": digest.hexdigest()})
    return inventory


def _read_provider_input(provider: str, input_path: str) -> Any:
    """Read a provider JSON file or a supported export directory."""
    path = Path(input_path)
    if not path.is_dir():
        return _read_json(input_path)
    if provider not in {"chatgpt", "virtual"}:
        raise ValueError("directory imports are currently supported only for chatgpt and virtual")

    conversations_path = path / "conversations.json"
    if not conversations_path.is_file():
        raise ValueError(f"Export directory is missing {conversations_path.name}")
    document: dict[str, Any] = {"conversations": _read_json(str(conversations_path))}
    optional_files = {
        "library_files.json": "library_files",
        "export_manifest.json": "export_manifest",
        "conversation_asset_file_names.json": "conversation_asset_file_names",
    }
    for filename, key in optional_files.items():
        candidate = path / filename
        if candidate.is_file():
            document[key] = _read_json(str(candidate))
    nested_manifest = path / "sites" / "export_manifest.json"
    if nested_manifest.is_file():
        document["sites_export_manifest"] = _read_json(str(nested_manifest))
    document["file_inventory"] = _file_inventory(path)
    return document


def _repository(args: argparse.Namespace) -> SQLiteRepository:
    return SQLiteRepository(args.database)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rellune", description="Local Rellune archive harness")
    parser.add_argument("--database", default="archive.sqlite3", help="SQLite archive path")
    commands = parser.add_subparsers(dest="command", required=True)

    import_command = commands.add_parser("import", help="Import a provider export")
    import_command.add_argument("provider", choices=("virtual", "chatgpt", "grok"))
    import_command.add_argument("input", help="JSON export file or supported export directory")

    search_command = commands.add_parser("search", help="Search active canonical records")
    search_command.add_argument("query")
    search_command.add_argument("--provider")
    search_command.add_argument("--account", default="local-account")
    search_command.add_argument("--limit", type=int, default=20)
    search_command.add_argument("--project")
    search_command.add_argument("--tag")

    browse_command = commands.add_parser("browse", help="Browse one canonical conversation")
    browse_command.add_argument("conversation_id")

    commands.add_parser("rebuild", help="Rebuild the FTS5 projection")
    commands.add_parser("validate", help="Validate canonical archive relationships")
    project_command = commands.add_parser("project", help="Create a project")
    project_command.add_argument("name")
    tag_command = commands.add_parser("tag", help="Create a tag")
    tag_command.add_argument("name")
    organize_command = commands.add_parser("organize", help="Attach projects and tags to a conversation")
    organize_command.add_argument("conversation_id")
    organize_command.add_argument("--project-id", action="append", default=[])
    organize_command.add_argument("--tag-id", action="append", default=[])
    export_command = commands.add_parser("export", help="Export a deterministic canonical archive")
    export_command.add_argument("output", nargs="?", help="Output JSON path; stdout when omitted")
    delete_command = commands.add_parser("delete", help="Permanently delete an account or conversation")
    delete_command.add_argument("--conversation-id")
    backup_command = commands.add_parser("backup", help="Create a SQLite backup")
    backup_command.add_argument("output")
    restore_command = commands.add_parser("restore", help="Restore a SQLite backup")
    restore_command.add_argument("source")
    restore_command.add_argument("output")
    verify_backup_command = commands.add_parser("verify-backup", help="Verify a SQLite archive backup")
    verify_backup_command.add_argument("path")
    retain_command = commands.add_parser("retain", help="Retain a source file under the managed archive directory")
    retain_command.add_argument("input")
    purge_command = commands.add_parser("purge-source", help="Purge a retained source by reference")
    purge_command.add_argument("source_ref")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    repository = _repository(args)
    try:
        if args.command == "import":
            summary = ImportPipeline(repository=repository, include_reference=args.provider == "virtual").import_document(
                args.provider, _read_provider_input(args.provider, args.input), input_name=args.input
            )
            print(json.dumps(asdict(summary), ensure_ascii=False, sort_keys=True))
            return 0 if summary.status == "completed" else 1
        if args.command == "search":
            hits = SearchService(repository).search(
                args.query, account_id=args.account, provider=args.provider, limit=args.limit
                , project=args.project, tag=args.tag
            )
            print(json.dumps([asdict(hit) for hit in hits], ensure_ascii=False, sort_keys=True))
            return 0
        if args.command == "browse":
            conversation = SearchService(repository).browse_conversation(args.conversation_id)
            if conversation is None:
                print(json.dumps({"error": "conversation not found"}))
                return 1
            print(json.dumps(asdict(conversation), ensure_ascii=False, sort_keys=True))
            return 0
        if args.command == "rebuild":
            print(json.dumps({"indexed_messages": SearchService(repository).rebuild()}))
            return 0
        if args.command == "project":
            print(json.dumps({"project_id": OrganizationService(repository).create_project(args.name)}))
            return 0
        if args.command == "tag":
            print(json.dumps({"tag_id": OrganizationService(repository).create_tag(args.name)}))
            return 0
        if args.command == "organize":
            print(json.dumps(OrganizationService(repository).organize(args.conversation_id, project_ids=args.project_id, tag_ids=args.tag_id)))
            return 0
        if args.command == "export":
            content = export_json(repository)
            if args.output:
                Path(args.output).write_text(content + "\n", encoding="utf-8")
            else:
                print(content)
            return 0
        if args.command == "delete":
            print(json.dumps(repository.delete_data(conversation_id=args.conversation_id)))
            return 0
        if args.command == "backup":
            report = ArchiveBackupService.create_backup(repository, args.output)
            print(json.dumps(asdict(report), ensure_ascii=False, sort_keys=True))
            return 0 if report.valid else 1
        if args.command == "restore":
            report = ArchiveBackupService.restore(args.source, args.output)
            print(json.dumps(asdict(report), ensure_ascii=False, sort_keys=True))
            return 0 if report.valid else 1
        if args.command == "verify-backup":
            report = ArchiveBackupService.verify(args.path)
            print(json.dumps(asdict(report), ensure_ascii=False, sort_keys=True))
            return 0 if report.valid else 1
        if args.command == "retain":
            content = Path(args.input).read_bytes()
            print(json.dumps(repository.retain_source(content), ensure_ascii=False, sort_keys=True))
            return 0
        if args.command == "purge-source":
            print(json.dumps({"purged": repository.purge_source(args.source_ref)}))
            return 0
        errors = ImportPipeline(repository=repository).validate()
        print(json.dumps({"errors": errors}, ensure_ascii=False, sort_keys=True))
        return 0 if not errors else 1
    finally:
        repository.close()


if __name__ == "__main__":
    raise SystemExit(main())
