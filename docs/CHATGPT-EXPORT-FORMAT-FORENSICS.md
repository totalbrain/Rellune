# مستند جامع ساختار و محتویات Export دادهٔ ChatGPT

## وضعیت و روش شواهد

این سند برای طراحی مفسر و Mapper پروژهٔ ChatBus نوشته شده است. هدف آن مستندسازی ساختار قابل مشاهدهٔ Export، تفکیک واقعیت‌های تأییدشده از فرضیه‌ها، ثبت ابهام‌ها، و تعریف نمونه‌هایی است که می‌توانند هر ابهام را برطرف کنند.

تاریخ تهیه: ۲۰۲۶-۱۲-۱۶

سطح شواهد:

- تأییدشده در Export واقعی: از فایل‌های Export واقعی کاربر و گزارش Deep Inspection استخراج شده است.
- تأییدشده در کد/تست: در Adapter و fixtureهای پروژهٔ ChatBus آزمایش شده است.
- گزارش‌شده توسط جامعه: در پروژه‌ها یا بحث‌های عمومی دیده شده، اما قرارداد رسمی OpenAI نیست.
- نامشخص: برای نتیجه‌گیری به نمونهٔ دیگری نیاز دارد.

## ۱. آنچه OpenAI رسماً اعلام می‌کند

OpenAI Export را به‌عنوان یک ZIP شامل تاریخچهٔ گفتگو و سایر داده‌های مرتبط ارائه می‌کند. راهنمای رسمی فعلی می‌گوید ZIP جدید معمولاً شامل index.html به‌عنوان viewer و فایل‌های داده، از جمله JSON گفتگوها، است؛ Exportهای قدیمی‌تر ممکن است به‌جای آن chat.html داشته باشند. Viewer فایل‌ها را در مرورگر محلی پردازش می‌کند و فایل اصلی را تغییر نمی‌دهد.

منبع رسمی: [Exporting your ChatGPT history and data](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data)

در حساب‌های شخصی واجد شرایط، درخواست Export از مسیر Settings → Data controls → Export data یا Privacy Portal انجام می‌شود. در Business، Enterprise و Healthcare، self-service export ممکن است در دسترس نباشد و باید از مدیر workspace پیگیری شود؛ Edu به تنظیم مدیر وابسته است.

منبع رسمی: [Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt)

اگر Export ناقص به نظر می‌رسد، OpenAI پیشنهاد می‌کند حساب و workspace درست بررسی شود، Export از Privacy Portal تکرار شود و در صورت تداوم مشکل، نمونهٔ دقیق دادهٔ مفقود، تاریخ تقریبی و این‌که داده هنوز در ChatGPT یا Codex دیده می‌شود یا نه، به Support اعلام شود. Chat حذف‌شده از طریق Export قابل بازیابی نیست.

منبع رسمی: [Privacy Center in ChatGPT](https://help.openai.com/en/articles/20001488-privacy-center-in-chatgpt)

OpenAI در این منابع عمومی، schema پایدار و رسمی برای همهٔ JSONها، mapping، content.parts، assetها یا index.html منتشر نکرده است. بنابراین نام فیلدها و معنای دقیق آن‌ها باید برای هر نسل Export با شواهد واقعی اعتبارسنجی شود.

## ۲. شواهد Export واقعی بررسی‌شده

گزارش واقعی کاربر با Inspect-ChatGPT-Export-Deep.ps1 چنین تصویری داده است:

| شاخص | مقدار مشاهده‌شده |
|---|---:|
| فایل‌ها | ۱۷ |
| JSONها | ۹ |
| مکالمه‌ها | ۵ |
| mapping nodeها | ۴۹ |
| پیام‌های دارای message | ۴۴ |
| یال‌های قابل بازسازی | ۴۴ |
| رکوردهای library_files | ۶ |
| فایل‌های .dat | ۶ |
| خطاهای اسکن | ۰ |
| اندازهٔ index.html | ۱۷٬۶۴۴٬۱۹۰ بایت |

۴۹ node با ۴۴ پیام قابل انتقال برابر نیست. برخی nodeها root sentinel یا stubهای بدون message هستند و نباید به‌صورت پیام جعلی وارد مدل canonical شوند.

## ۳. فهرست فایل‌های Export واقعی

| فایل | نقش مشاهده‌شده | وضعیت نگاشت |
|---|---|---|
| conversations.json | مجموعهٔ اصلی گفتگوها و mapping پیام‌ها | منبع اصلی فعلی |
| library_files.json | رکوردهای Library، نام، نوع، اندازه و شناسهٔ فایل | association فایل‌ها |
| conversation_asset_file_names.json | نگاشت نام‌های asset به گفتگو/فایل | نیازمند نمونه‌های بیشتر |
| export_manifest.json | manifest سطح Export | بررسی completeness و omission |
| sites/export_manifest.json | manifest مرتبط با sites | معنای دقیق فیلدها نامشخص |
| user.json | اطلاعات حساب کاربر | حساس؛ کمینه‌سازی شود |
| user_settings.json | تنظیمات کاربر | حساس و version-dependent |
| ads.json | داده‌های مرتبط با ads | معنای کامل نامشخص |
| sectioned_conversations.json | در Export واقعی آرایهٔ خالی | باید در Exportهای دیگر بررسی شود |
| index.html | viewer محلی Export | parser مستقل و محدود لازم دارد |
| THIRD_PARTY_NOTICES.txt | اعلان مجوز کتابخانه‌های ثالث | دادهٔ مکالمه نیست |
| file_*.dat | فایل‌های باینری/asset با شناسهٔ opaque | باید با JSON تطبیق داده شود |

نباید فقط وجود conversations.json فرض شود. گزارش‌های جامعه از Exportهای shardشده با نام‌هایی مانند conversations-000.json و conversations-001.json نیز خبر می‌دهند. این موضوع قرارداد رسمی OpenAI نیست و باید به‌صورت قابلیت تشخیص و گزارش پیاده شود.

منبع جامعه: [Decoding exported data](https://community.openai.com/t/decoding-exported-data-by-parsing-conversations-json-and-or-chat-html/403144?page=2)

## ۴. ساختار conversations.json

در Export بررسی‌شده، ریشهٔ فایل یک آرایه از conversation objectهاست:

~~~json
[
  {
    "id": "conversation-id",
    "title": "Conversation title",
    "create_time": 1792497500.168,
    "update_time": 1792499162.635,
    "mapping": {
      "node-id": {
        "id": "node-id",
        "parent": "parent-node-id",
        "children": ["child-node-id"],
        "message": {}
      }
    },
    "current_node": "node-id",
    "default_model_slug": "...",
    "metadata": {}
  }
]
~~~

فیلدهای id و conversation_id هر دو باید پذیرفته شوند. فیلدهای ناشناخته نباید حذف شوند؛ باید در source extension یا raw evidence نگه‌داری شوند.

### فیلدهای سطح conversation

| فیلد | معنای محتمل | وضعیت |
|---|---|---|
| id / conversation_id | شناسهٔ گفتگو | تأییدشده |
| title | عنوان قابل نمایش | تأییدشده |
| create_time | زمان ایجاد، ظاهراً epoch seconds اعشاری | تأییدشده |
| update_time | آخرین تغییر | تأییدشده |
| mapping | گراف nodeهای پیام | تأییدشده |
| current_node | node مسیر فعال یا فعلی | گزارش‌شده؛ نیازمند آزمایش |
| default_model_slug | شناسه/slug مدل | در schemaهای قبلی |
| gizmo_id | GPT یا Project احتمالی | جامعه؛ قرارداد رسمی نیست |
| is_archived / is_starred | وضعیت گفتگو | نیازمند Export مناسب |
| metadata | metadata سطح گفتگو | version-dependent |
| plugin_ids / voice / conversation_origin | قابلیت یا مبدأ گفتگو | در کدهای قبلی مشاهده شده؛ نیازمند تطبیق |

## ۵. mapping و بازسازی گراف

mapping را نباید به‌صورت فهرست خطی خواند. هر کلید معمولاً node id است و مقدار آن می‌تواند parent، children و message داشته باشد.

### Rootها

در Export واقعی مقدار client-created-root در parent دیده شد. این مقدار پیام واقعی نیست؛ sentinel ریشه است.

- nodeی که parent آن client-created-root است، از نظر گراف root محسوب می‌شود؛
- خود sentinel نباید به جدول messages وارد شود؛
- node بدون message باید به‌عنوان graph evidence نگه‌داری شود؛
- root stub و first user message ممکن است هر دو در گزارش root ظاهر شوند.

### Parent و children

دو نوع evidence باید جدا شود:

1. children صریح: لینکی که در خود node ثبت شده است.
2. children بازسازی‌شده: گروه‌بندی همهٔ nodeها بر اساس parent.

در بعضی نسل‌ها children حذف یا ناقص شده است؛ بنابراین parent pointer باید منبع اصلی بازسازی باشد. گزارش جامعه نیز همین تفاوت را برای Exportهای جدید گزارش کرده است.

منبع جامعه: [convoviz export-format notes](https://github.com/mohamed-chs/convoviz/blob/main/docs/dev/export-format.md)

### Branchها و مسیر فعال

یک conversation می‌تواند چند branch داشته باشد؛ مثلاً پس از regenerate یا edit. دو خروجی باید جدا نگه داشته شوند:

- گراف کامل: همهٔ پیام‌ها و branchها برای آرشیو؛
- مسیر فعال: مسیر current_node تا root برای بازسازی نسخهٔ قابل نمایش.

مرتب‌سازی صرفاً بر اساس timestamp branchها را از بین می‌برد.

## ۶. ساختار message

الگوی مشاهده‌شده:

~~~json
{
  "id": "message-id",
  "author": {
    "role": "user | assistant | system | tool | ..."
  },
  "create_time": 1792497500.168,
  "update_time": 1792497500.5,
  "content": {
    "content_type": "text | multimodal_text | thoughts | reasoning_recap | ...",
    "parts": ["text or structured object"]
  },
  "status": "...",
  "recipient": "...",
  "channel": "...",
  "metadata": {},
  "parent": "parent-message-or-node-id"
}
~~~

در Export واقعی نقش‌های user و assistant و انواع thoughts و reasoning_recap دیده شدند. وجود این typeها به‌معنای دسترسی به chain-of-thought پنهان نیست؛ فقط یعنی Export رکوردی با این content_type دارد و باید raw آن حفظ شود.

### Role و author

Role باید از message.author.role خوانده شود. نقش ناشناخته باید حفظ و warning شود. تبدیل model به assistant فقط با policy صریح مجاز است و مقدار اصلی نباید حذف شود.

### Timestamp

زمان‌ها در Export واقعی عدد اعشاری epoch seconds بودند. مقدار خام باید بدون گرد کردن حفظ و در کنار نمایش ISO-8601 نگه‌داری شود.

### Status، recipient، channel و metadata

این فیلدها برای تشخیص tool route، پیام‌های سیستمی و نتایج ابزار مهم‌اند. حتی اگر مدل canonical ستون مستقل نداشته باشد، raw record و metadata باید در extension/provenance بمانند.

## ۷. content و content.parts

content.parts آرایهٔ همگن تضمین‌شده نیست:

| نوع | نمونه | نگاشت پیشنهادی |
|---|---|---|
| text | رشته | ContentPart(kind=text) |
| multimodal_text | ترکیب رشته و object | چند ContentPart مستقل |
| image_asset_pointer | object با pointer و MIME | image + asset metadata |
| asset_pointer | pointer به فایل | file یا unknown تا MIME مشخص شود |
| thoughts | ساختار غیرمتنی | unknown با raw preservation |
| reasoning_recap | ساختار خلاصه/استدلال | unknown با raw preservation |
| code-like object | زبان و متن | code در صورت evidence |
| link-like object | URL یا reference | link در صورت evidence |

متن و asset در یک message نباید با concatenate ساده به یک string تبدیل شوند. ترتیب partها، نوع اصلی، pointer، MIME و raw object باید حفظ شود.

## ۸. attachment، Library و .dat

در Export واقعی یک pointer مانند نمونهٔ زیر دیده شد:

~~~text
sediment://file_000000003f608211aa20c0f0d49bd6ef
~~~

همان شناسه با یک فایل فیزیکی .dat و یک رکورد library_files.json قابل تطبیق بود. در عین حال، همهٔ فایل‌های .dat الزاماً به‌صورت مستقیم به یک message وصل نشدند.

سطح اطمینان association:

- Confirmed-in-message: pointer داخل content.parts است.
- Confirmed-name-match: شناسه/نام Library با فایل فیزیکی همخوان است.
- Heuristic-size-match: فقط اندازه یا نشانهٔ ضعیف مشترک است.

نبودن ارتباط مستقیم به‌معنای بلااستفاده بودن فایل نیست. بحثی در OpenAI Developer Community مواردی از رکوردهای Library را گزارش کرده که در JSON بودند اما فایل متناظر در ZIP نبود. این تأیید رسمی رفتار عمومی نیست، اما دلیل کافی برای ثبت missing reference و مقایسهٔ چند Export است.

منبع جامعه: [Missing Library Files After ChatGPT Data Export](https://community.openai.com/t/missing-library-files-after-chatgpt-data-export/1392791)

## ۹. index.html و chat.html

OpenAI index.html را viewer رسمی Export معرفی می‌کند و Exportهای قدیمی‌تر ممکن است chat.html داشته باشند. بنابراین این فایل مهم است، اما الزاماً منبع canonical خام نیست.

در Export واقعی:

- عنوان Your Privacy Export بود؛
- عنصر root با id برابر root دیده شد؛
- فایل حدود ۱۷٫۶ MB بود؛
- JavaScript/React بخش بزرگی از فایل را تشکیل می‌داد؛
- اسکن Regex روی متن خام false positive ایجاد می‌کرد؛
- شمارش واژه‌های conversation یا message قابل تبدیل مستقیم به تعداد پیام نیست.

روش صحیح:

1. HTML را ابتدا به‌عنوان viewer محلی و resource loader بررسی کنید.
2. script، style، asset و embedded data را جداگانه ثبت کنید.
3. اگر JSON یا state تعبیه‌شده پیدا شد، محل دقیق و confidence را ثبت کنید.
4. از Regex برای شمارش خام پیام استفاده نکنید.
5. اختلاف HTML و conversations.json را به‌صورت discrepancy report نگه دارید.

## ۱۰. Manifest و داده‌های کاربر

Manifestها برای پاسخ به این پرسش‌ها مهم‌اند:

- چه فایل‌هایی در Export قرار گرفته‌اند؟
- آیا omission یا redaction ثبت شده است؟
- نسخه یا زمان درخواست چیست؟
- آیا corpus ناقص اعلام شده است؟
- آیا فایل‌ها از چند بخش یا سرویس آمده‌اند؟

user.json و user_settings.json حساس‌اند. در ChatBus بهتر است email، birth data و شناسه‌های شخصی در گزارش AI redact شوند و فقط فیلدهای لازم برای mapping ذخیره شوند.

## ۱۱. ابهام‌ها و نمونهٔ لازم

| ابهام | نمونه یا سناریوی لازم |
|---|---|
| current_node دقیقاً مسیر UI است یا آخرین node؟ | گفتگو با regenerate و branchهای متعدد |
| آیا children در نسل جدید حذف شده؟ | دو Export از یک گفتگو در تاریخ‌های متفاوت |
| تفاوت node id و message id چیست؟ | conversation با idهای متفاوت برای node و message |
| معنی gizmo_id چیست؟ | یک چت عادی، یک GPT و یک Project |
| completeness فایل‌های Library چقدر است؟ | Export Settings و Privacy Portal از یک حساب |
| انواع pointer چیست؟ | upload تصویر، PDF، فایل متنی و DALL·E |
| thoughts و reasoning_recap چه معنایی دارند؟ | گفتگو با قابلیت/مدلی که این typeها را تولید کند |
| tool routing چگونه ذخیره می‌شود؟ | web، code interpreter، file search و connector |
| voice چگونه به transcript/audio وصل می‌شود؟ | Advanced Voice با چند segment |
| chat.html و index.html چه تفاوتی دارند؟ | یک Export قدیمی و یک Export جدید |
| آیا conversations shard می‌شود؟ | Export دارای conversations-000.json و shardهای دیگر |
| Project metadata کجا ذخیره می‌شود؟ | حسابی با چند Project و فایل Project |
| deleted، archived و temporary چه تفاوتی در Export دارند؟ | مقایسهٔ چهار وضعیت گفتگو |
| نقش sectioned/group/ads/sites چیست؟ | Exportی که این فایل‌ها non-empty باشند |

## ۱۲. ماتریس تست پیشنهادی

برای Mapper production-grade حداقل این سناریوها لازم است:

1. Small text-only: یک user و یک assistant.
2. Branching: regenerate، edit و چند leaf.
3. Multimodal: متن، تصویر، PDF و فایل ناشناخته.
4. Tool-heavy: web، code interpreter و file search.
5. Project/GPT: گفتگو در Project و custom GPT.
6. Voice: transcript و audio segment.
7. Old format: Export دارای chat.html.
8. Current format: Export دارای viewer جدید و manifest.
9. Large/sharded: Export چندبخشی.
10. Missing assets: pointer موجود ولی فایل غایب.
11. Privacy Portal comparison: همان حساب از دو مسیر Export.
12. Workspace variation: personal، Edu مجاز و managed workspace در صورت دسترسی.

برای هر سناریو باید count، hash، تعداد conversation/node/message/asset، root/leaf/orphan، role/content type، missing id، warning، discrepancy و نتیجهٔ validate ثبت شود.

## ۱۳. نمونهٔ sanitized موردنیاز

لازم نیست کل محتوای خصوصی ارسال شود. بستهٔ مناسب:

~~~text
sample-export/
  conversations.json
  library_files.json
  conversation_asset_file_names.json
  export_manifest.json
  sites/export_manifest.json
  index.html یا chat.html
  چند asset کوچک با همان شناسه‌ها
  sample-inventory.csv
~~~

در sanitization:

- متن، email، نام، URL خصوصی و token جایگزین شوند؛
- کلیدها، نوع‌ها، parent/children، تعداد parts و MIME حفظ شوند؛
- شناسه‌ها deterministic ولی ناشناس شوند؛
- حداقل یک pointer موجود و یک pointer مفقود حفظ شود؛
- برای مقایسهٔ دو Export، شناسه‌های ساختاری یکسان بمانند.

## ۱۴. روش مکاتبه با OpenAI و جامعه

### Support رسمی

برای missing file، ناقص بودن Export یا پرسش schema، از chat bubble پایین help.openai.com استفاده کنید. شرح مسئله، مراحل تکرار، timestamp با timezone، plan/workspace، countها، hashها و sample redacted را ارائه کنید. رمز عبور و one-time code را ارسال نکنید.

منبع رسمی: [How can I contact support?](https://help.openai.com/en/articles/6614161-how-can-i-contact-support)

قالب پیشنهادی:

~~~text
Subject: ChatGPT data export completeness / schema question

Account/workspace type:
Export route: ChatGPT Settings or Privacy Portal
Export request date and timezone:
Archive SHA-256:

Observed issue:
- conversations.json count:
- mapping node count:
- library_files count:
- physical asset count:
- missing references:
- whether data is still visible in ChatGPT/Codex:

Questions:
1. Is this omission expected?
2. Is the export format versioned?
3. Which file is authoritative for conversations and assets?
4. Can missing data be re-exported or recovered?
~~~

### OpenAI Developer Community

برای بحث عمومی به community.openai.com بروید و از دستهٔ ChatGPT، Bugs یا Feature requests استفاده کنید. دادهٔ خصوصی را منتشر نکنید؛ فقط count، hash، field name، نمونهٔ synthetic و case number را به اشتراک بگذارید.

بحث‌های مفید:

- [Decoding exported data](https://community.openai.com/t/decoding-exported-data-by-parsing-conversations-json-and-or-chat-html/403144?page=2)
- [Missing Library Files](https://community.openai.com/t/missing-library-files-after-chatgpt-data-export/1392791)
- [Exporting by Projects](https://community.openai.com/t/exporting-chatgpt-history-can-you-please-add-exporting-by-projects-option/1387508)

این بحث‌ها evidence جامعه‌اند، نه قرارداد رسمی OpenAI.

### GitHub و پروژه‌های community

برای مقایسهٔ parserها و تغییرات version-to-version:

- [chatgpt-conversation-export format notes](https://github.com/ThierryAbalea/chatgpt-conversation-export/blob/main/docs/format.md)
- [convoviz export-format notes](https://github.com/mohamed-chs/convoviz/blob/main/docs/dev/export-format.md)
- [chatgpt-export-reader](https://github.com/marelucent/chatgpt-export-reader/blob/main/convert.py)

## ۱۵. تصمیم معماری ChatBus

Mapper باید چهار لایه را جدا نگه دارد:

1. Raw evidence: رکورد خام، مسیر source و hash.
2. Structural graph: node، parent، child، root sentinel، current node و branch.
3. Canonical message: role، زمان، content parts و parent canonical id.
4. Loss report: warning، unknown field، missing asset، unresolved parent و heuristic association.

هیچ parser نباید صرفاً با مرتب‌سازی زمانی branchها را حذف کند. هیچ فایل .dat نباید به‌دلیل نام ناشناخته حذف یا بلااستفاده فرض شود. هیچ index.html نباید با Regex ساده به فهرست پیام تبدیل شود. هیچ فیلد ناشناخته‌ای نباید بدون raw evidence دور انداخته شود.

## ۱۶. جمع‌بندی

در Export واقعی، conversations.json بهترین منبع ساختاری conversation و message graph است؛ index.html viewer و منبع کمکی برای نمایش/مقایسه است؛ library_files.json و فایل‌های .dat برای association فایل‌ها ضروری‌اند؛ manifestها برای completeness مهم‌اند؛ و user/settings حساس و version-dependent هستند.

Export یک API contract عمومی و versioned با schema کامل نیست. هدف درست، parserی است که evidence-driven، مقاوم در برابر تغییر schema، loss-aware و قابل اعتبارسنجی باشد و برای هر Export جدید regression report تولید کند.

