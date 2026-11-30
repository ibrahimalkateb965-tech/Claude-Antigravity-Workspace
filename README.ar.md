<div dir="rtl">

**[🌐 Read in English (README.md)](README.md) | [العربية] | [📘 دليل الاستخدام (USER_GUIDE.md)](USER_GUIDE.md)**

# ⚡ منظومة AgentFleet — إطار عمل تنسيق أسطول الوكلاء متعدد الواجهات الطرفية (Multi-CLI Fleet)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-brightgreen.svg)](pyproject.toml)
[![Fleet: 5 Sequential Worker Lanes](https://img.shields.io/badge/Fleet-5%20Sequential%20Worker%20Lanes-purple.svg)](fleet_config.json)
[![Hooks: 33 Triggers](https://img.shields.io/badge/Hooks-33%20Automated%20Triggers-cyan.svg)](HOOKS_GUIDE.md)
[![Brain Boot: 3 Files / 25 KB](https://img.shields.io/badge/Brain%20Boot-3%20Files%20%2F%2025%20KB-gold.svg)](AGENTS.md)

مرحباً بك في المستودع المرجعي مفتوح المصدر لمنظومة **AgentFleet** (`Claude & Antigravity Ecosystem`).
صُممت هذه المنظومة لتمكين المطورين من تنسيق أسطول متكامل من وكلاء البرمجة الطرفيين (**Claude Code CLI**، **Antigravity CLI / agcli**، **OpenCode CLI**، و **Codex CLI**) وفق مبادئ فصل المسؤوليات، القراءة المتدرجة، وبوابات الجودة والاختبار الصارمة.

---

## 🌟 المعمارية الهندسية وتوزيع الأدوار وبوابة الاختبار

تعتمد المنظومة على تقسيم منضبط للمهام عبر **5 مسارات عمال متسلسلة (Five Sequential Worker Lanes)** وبوابة اختبار حصرية:

* **Claude Code CLI (`Opus 5.5 Max / Sonnet 5.5`):** التخطيط المعماري، التدقيق التنافسي (Devil's Advocate)، و**بوابة الاختبار الحصرية (`[C-21]`)**؛ حيث يتولى حصرياً تشغيل حزم الاختبارات التلقائية وإصدار ختم الاعتماد النهائي `[APPROVED]`. وفي حال غيابه أثناء التبديل الاحتياطي (Failover)، تُوسم التسليمات بـ `[PROVISIONAL]` حتى يعتمدها.
* **Antigravity CLI (`agcli` - Gemini 3.8 Flash High):** المنفذ الطرفي لبناء الواجهات وتجارب الويب والهواتف عبر **5 مسارات عمال معزولة تعمل بالتتابع المتسلسل** (عملية واحدة في كل مرة على Windows وفق القيد `[C-78]`) مع تبديل احتياطي محدد.
* **OpenCode CLI (`GLM 5.3 Flash` / `Meta Muse Spark 1.3`):** التنفيذ الطرفي السريع للسكربتات وقواعد البيانات والخدمات الخلفية، مع الاقتصار على الفحوصات الثابتة فقط.
* **Codex CLI (`GPT-6.2 Soul`):** الخوارزميات المعقدة، إعادة الهيكلة العميقة، والمراجعة الثابتة للتكوين والأكواد.
* **Antigravity IDE:** قمرة القيادة التفاعلية للمراجعة البصرية وإدارة السياق والذاكرة.

```mermaid
flowchart TD
    User["المطور / طلب المهمة"] --> Master["المنسق الرئيسي\n(Claude Code CLI & Antigravity IDE)"]
    Master -->|5 مسارات عمال متسلسلة| Workers["تنفيذ الدفعات (بحد أقصى 4 ملفات)\n(agcli • OpenCode • Codex)"]
    Workers -->|فحوصات ثابتة فقط + أدلة QA| Gate{"بوابة الاختبار والاعتماد [C-21]"}
    Gate -->|Claude Code يشغل الاختبارات حصرياً| Approved["[APPROVED] — جاهز للدمج"]
    Gate -->|فشل / تراجع| Workers
```

---

## 🧠 حوكمة السياق وحدود الـ Brain (3 ملفات / 25 كيلوبايت)

للحفاظ على دقة الانتباه ومنع تضخم التوكنز:
* **سقف إقلاع الجلسة (`[C-107]`):** يقتصر إقلاع الجلسة (Brain Boot) على **3 ملفات وبحد أقصى 25 KB** إجمالاً (ملف الدستور الجذري [AGENTS.md](AGENTS.md)، فهرس الحالة النشطة، وملاحظة مرجعية واحدة ذات صلة).
* **قاعدة الـ 300 سطر للنصوص العربية:** نظراً لأن ترميز UTF-8 العربي يستهلك بايتات مضاعفة، يُقاس تقسيم الملاحظات الدائمة بتجاوز **300 سطر** وليس بالحجم الخام بالبايت، بينما يبقى سقف **25 KB** خاصاً بإجمالي ملفات إقلاع الجلسة.
* **النطاق الذهبي (`30k – 300k` توكن):** المنطقة الخضراء (`< 180k`) للقراءة المتدرجة، الصفراء (`180k–240k`) لمقاطع الأسطر فقط، البرتقالية (`240k–300k`) لحفظ الحالة، والحمراء (`> 300k`) لتفعيل الخطاف 25 (التصفير الاستراتيجي).

---

## ⚡ التشغيل السريع والتحقق (60-Second Quickstart)

### 1. استنساخ المستودع والتثبيت القابل للتعديل (Editable Install)
من جذر المستودع، ثبّت حزمة `agentfleet` بالوضع القابل للتعديل (يتطلب Python 3.10+):
```bash
git clone https://github.com/ibrahimalkateb965-tech/Claude-Antigravity-Workspace.git
cd Claude-Antigravity-Workspace
pip install -e .
```

### 2. التحقق من الحالة والخطافات الـ 33 (`status` / `hooks`)
```bash
# عرض حالة الأسطول وتوزيع مسارات العمال والنماذج
agentfleet status

# فحص تسجيل الخطافات الـ 33 في الدليل المرجعي
agentfleet hooks
```

### 3. تهيئة مسار العمل الجماعي وفتح المكتبات التفاعلية
```bash
# تهيئة معاينة العمل الجماعي (الخطاف 31)
agentfleet teamwork init --name "Feature_X" --objective "Implement offline sync caching"
agentfleet teamwork status

# فتح مستكشف الخطافات التفاعلي في المتصفح
agentfleet hooks --open
```

*(اختياري لمستخدمي Windows)*: تتوفر سكربتات التهيئة المحمولة [setup_one_click.ps1](setup_one_click.ps1) و [setup_one_click.bat](setup_one_click.bat) لنسخ قوالب الإعدادات الآمنة دون المساس بأي ملفات اعتماد خاصة.

---

## 🧭 منظومة الخطافات التلقائية الـ 33 (33 System Hooks)

تضم المنظومة **33 خطافاً تلقائياً** موثقاً بالكامل في [HOOKS_GUIDE.md](HOOKS_GUIDE.md) ومصنفاً في [HOOKS_GUIDE.xlsx](HOOKS_GUIDE.xlsx)، ويمكن استعراضها تفاعلياً عبر [مكتبة الخطافات الديناميكية](03_Dynamic_Hooks_Library/index.html):

| النطاق | أبرز الخطافات والوظائف |
| :-: | :--- |
| **1 – 8** | التهيئة الافتتاحية (`بسم الله`)، هندسة السياق، تخصيص الوكلاء وتقليم الفائض، تصحيح المسار، خط الإنتاج البرمجي، التكامل الفني، تدقيق DRY، ودرع الأمان السداسي (`vibe-coding-security-shield`). |
| **9 – 18** | تحديث المكتبات والنماذج، الفحص قبل الإطلاق، تحليل الأعطال، إدارة Git، توثيق الإنجازات، الذاكرة المستدامة، التحليل البعدي، تنظيم الأقراص والمسارات، وبوت المراسلة عن بعد. |
| **19 – 24** | بوابات الحراسة والمراجعة التنافسية، **الخطاف 20** (تكامل الموارد، `modern-web-guidance`، `chrome-extensions`، `markitdown-extractor`، `find-skills`، فحص قدرات الـ GPU المدعومة، والمراجعة الدفاعية للأكواد والإعدادات)، المزامنة والمساهمة بـ PR، قيادة الأسطول (22)، تحويل السكربتات إلى MCP (23)، ومسارات n8n (24). |
| **25 – 33** | التصفير الاستراتيجي (25)، أمين مكتبة الأوامر [مكتبة الأوامر.xlsx](مكتبة%20الأوامر.xlsx) (26)، مستشار السياق (27)، تطهير أدوات المحرر (28)، معايرة مصفوفة النماذج (29)، استهداف مساحات العمل (30)، العمل الجماعي للأسطول (31)، حوكمة Loka الجراحية (32)، وبروتوكول التطوير الأسبوعي للقواعد خماسي البوابات [PROMPT_FLEET_REFACTORING.md](PROMPT_FLEET_REFACTORING.md) (33). |

---

## 📂 هيكلية المستودع (Repository Structure)

```text
Claude-Antigravity-Workspace/
├── pyproject.toml                   # إعدادات الحزمة والتثبيت القابل للتعديل (pip install -e .)
├── LICENSE                          # رخصة MIT مفتوحة المصدر
├── README.md                        # الدليل الإنجليزي الرئيسي
├── README.ar.md                     # الدليل العربي المتكامل
├── USER_GUIDE.md                    # دليل التشغيل والاستخدام التفصيلي
├── AGENTS.md                        # الدستور الموحد وقواعد الحوكمة
├── fleet_config.json                # مصفوفة النماذج و 5 مسارات عمال متسلسلة
├── HOOKS_GUIDE.md                   # المرجع الرسمي للخطافات الـ 33
├── HOOKS_GUIDE.xlsx                 # مصنف الإكسيل المولد للخطافات الـ 33
├── ACTIVE_CONTEXT_INJECTION.md      # القيود التقنية الإلزامية وإقلاع الجلسة
├── tools/                           # أدوات الأسطول والأتمتة
│   ├── cli.py                       # نقطة دخول CLI الموحدة (status, hooks, teamwork)
│   ├── fleet_teamwork_orchestrator.py
│   ├── prompt_library_curator.py
│   └── ag_context_monitor.py
├── .agents/                         # بطاقات الوكلاء الفرعيين والمهارات المعيارية
│   ├── Sub_Agent/                   # تعريفات الأدوار التخصصية
│   ├── skills/                      # المهارات القابلة لإعادة التوزيع
│   └── fleet_teamwork/              # سجلات الحالة للبوابات
├── 03_Dynamic_Hooks_Library/        # مستكشف الخطافات التفاعلي (HTML)
├── 03_Dynamic_Prompt_Library/       # مستكشف مكتبة الأوامر التفاعلي (HTML)
└── .github/workflows/               # مسارات التكامل والفحص المستمر (CI)
```

---

## 🤝 المشاركة والأمان والترخيص

* للمساهمة بمهارات جديدة أو تحسينات، راجع [CONTRIBUTING.md](CONTRIBUTING.md).
* للإبلاغ الخاص عن الثغرات الأمنية أو استفسارات الخصوصية، راجع [SECURITY.md](SECURITY.md) وتقيد بـ [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
* هذا المشروع مرخص بموجب [رخصة MIT](LICENSE).

</div>
