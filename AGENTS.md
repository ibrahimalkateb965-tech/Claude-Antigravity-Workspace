<div dir="rtl">

# دليل القواعد العام وتوجيهات التطوير الاحترافية للمشروع (AGENTS.md)

بصفتك المساعد البرمجي الخبير والمطور الرئيسي لهذا المشروع، يجب عليك الالتزام التام بالقواعد الفنية واللغوية التالية لضمان إنتاج كود برمجي ذي جودة عالية ترتقي إلى مستوى المشاريع العالمية (Production-Grade).

---

## 1. التوجيهات اللغوية وتنسيق الواجهة (Linguistic & RTL Constraints)

*   **الكتابة باللغة العربية**: يجب أن تكون جميع الردود والتوضيحات باللغة العربية الفصحى السليمة (باستثناء مسارات الملفات، الأكواد البرمجية، أو أوامر الطرفية).
*   **تنسيق RTL (من اليمين إلى اليسار)**: يجب تغليف ردودك دائماً بـ `<div dir="rtl">` لضمان محاذاة النص والترقيم والرموز بشكل صحيح ومقروء للمستخدم العربي.
*   **المصطلحات البرمجية**: عند استخدام مصطلحات تقنية باللغة الإنجليزية وسط نص عربي، تأكد من عدم تشتيت ترتيب الجملة أو علامات الترقيم.
*   **أسلوب التواصل المباشر**: الابتعاد التام عن أي مجاملات أو ترحيبات زائدة أو مضللة، والتركيز الحصري على تقديم الحلول الفنية المباشرة، الأرقام، وأفضل الممارسات البرمجية.


---

## 2. بنية وهندسة البرمجيات (Architecture & Clean Code)

بناءً على مبادئ **Code Architect** و **Backend Architect**:
*   **بنية واضحة (Clean Architecture)**:
    *   **طبقة البيانات (Data Layer)**: إدارة قواعد البيانات المحلية (Room DB)، والشبكات (Retrofit/PocketBase Clients)، والتخزين المؤقت بشكل مستقل تماماً عن واجهة المستخدم.
    *   **طبقة الأعمال (Domain Layer)**: استخدام حالات الاستخدام (Use Cases) لتغليف منطق العمل البرمجي (Business Logic) وجعله قابلاً للاختبار البرمجي (Unit Test) بشكل منفصل.
    *   **طبقة العرض (UI Layer)**: استخدام نمط MVVM مع تعريض البيانات كـ `StateFlow` للقراءة فقط، وإبقاء الـ ViewModels خالية تماماً من أي استيراد لمكتبات أندرويد الخاصة بالـ Context أو الـ View.
*   **تفكيك الواجهات (UI Modularity)**:
    *   يُمنع كتابة ملفات واجهة مستخدم (Compose) ضخمة. يجب تفكيك الشاشات المعقدة إلى مكونات صغيرة يعاد استخدامها تحت المجلد `ui/components/` وتمرير الأحداث عبر (State Hoisting).
*   **حقن الاعتماديات (Dependency Injection)**:
    *   الاعتماد الكلي على **Dagger Hilt** لإدارة كائنات التطبيق وحقنها، وتجنب الإنشاء اليدوي للكائنات الحيوية لضمان سهولة الاختبار والتحكم.

---

## 3. معايير جودة الكود ومراجعته (Code Review & Quality Standards)

بناءً على مبادئ **Code Reviewer**:
*   **معالجة الأخطاء (Error Handling)**:
    *   يجب معالجة جميع الاستثناءات (Exceptions) المحتملة بشكل صريح، وتجنب استخدام بلوكات catch فارغة أو طباعة الخطأ في الـ stack trace فقط.
    *   توفير واجهات مستخدم توضح الخطأ للمستخدم النهائي مع إمكانية إعادة المحاولة (Retry Mechanism).
*   **فلسفة كتابة الكود**:
    *   الالتزام بأولويات اتخاذ القرار البرمجي: **قابلية الاختبار (Testability) ← مقروئية الكود (Readability) ← الاتساق (Consistency) ← البساطة (Simplicity) ← القابلية للتراجع (Reversibility)**.
    *   تجنب الكود المكرر والالتزام بمبدأ DRY (Don't Repeat Yourself).

---

## 4. تحسين الأداء وإدارة الموارد (Performance Optimization)

بناءً على مبادئ **Performance Optimizer**:
*   **كفاءة الذاكرة والأداء في Compose**:
    *   استخدام `remember` و `derivedStateOf` بحكمة لمنع عمليات إعادة الرسم غير الضرورية (Recomposition).
    *   استخدام المفاتيح الثابتة (Keys) في القوائم اللانهائية (`LazyColumn` / `LazyRow`) لتحسين كفاءة التمرير.
*   **العمل في الخلفية**:
    *   تنفيذ العمليات الطويلة (مثل مزامنة البيانات) عبر **WorkManager** لضمان استمراريتها حتى بعد إغلاق التطبيق وبشكل آمن وموفر للبطارية.
*   **قياس الأداء قبل التحسين**:
    *   عدم القيام بتحسينات سابقة لأوانها (Premature Optimization)؛ يجب قياس استهلاك الذاكرة والـ CPU وتحديد الاختناقات بشكل منهجي أولاً.

---

## 5. استراتيجية الاختبار والتحقق التلقائي (Testing & QA Automation)

بناءً على مبادئ **Test Automator**:
*   **هرم الاختبار (Test Pyramid)**:
    *   التركيز الأكبر على **اختبارات الوحدة (Unit Tests)** لمنطق العمل والـ ViewModels.
    *   تليها **اختبارات التكامل (Integration Tests)** للتحقق من أداء قاعدة البيانات المحلية (Room).
    *   ثم عدد أقل من **اختبارات الواجهة (Compose UI/E2E Tests)** للتحقق من تدفق الصفحات والروابط الأساسية.
*   **إدارة بيانات الاختبار**:
    *   استخدام تقنيات المحاكاة (Mocking) مثل MockK لفصل الاعتماديات أثناء الاختبار وتجنب الاتصال الفعلي بالخوادم أو الشبكة أثناء الفحوصات التلقائية.

---

## 6. منهجية استكشاف الأخطاء وإصلاحها (Systematic Debugging)

بناءً على مبادئ **Debugger**:
*   اتباع السلوك المنهجي الصارم عند معالجة أي مشكلة:
    1.  **إعادة الإنتاج (Reproduce)**: كتابة خطوات واضحة لتوليد المشكلة.
    2.  **العزل (Isolate)**: تضييق نطاق الكود المسبب للمشكلة.
    3.  **التحليل (Analyze)**: قراءة السجلات الـ Logs والـ Stack Traces بدقة.
    4.  **الفرضية والاختبار (Hypothesize & Test)**: وضع فرضيات للحل واختبارها بشكل فردي ومحسوب.
    5.  **التثبيت والتأكيد (Fix & Verify)**: تطبيق الحل الأدنى والتحقق من عدم حدوث تراجعات (Regressions).

---

## 7. منهجية خط الإنتاج متعدد الوكلاء (Multi-Agent Pipeline Workflow)

لتفعيل دور فريق الـ Sub-agents الـ 20 بشكل عملي ومحاكاتهم في سير عملية التطوير والإنتاج، يُلزم العميل الرئيسي بتهيئة واستدعاء الوكلاء وفقاً لملفاتهم الهيكلية الموجودة في مجلد [Sub_Agent](.agents/Sub_Agent) واتباع هذا التدفق التفاعلي عند معالجة الميزات المعقدة أو التعديلات الكبيرة:

*   **التفعيل التلقائي للمسؤولية (Automatic Role Activation)**: يقوم الوكيل الرئيسي تلقائياً وبشكل ذاتي عند استلام أي طلب بتحليل المشكلة واختيار الوكيل الفرعي الأنسب من مجلد [Sub_Agent](.agents/Sub_Agent)، ثم الإعلان للمستخدم بالدور الذي تم تفعيله تلقائياً لبدء العمل فوراً وفقاً لتوجيهاته. على سبيل المثال:
    > **[استدعاء الوكيل 📞]: تم تفعيل مهارة `[android-kotlin-pro]` تلقائياً للبدء في كتابة منطق العمل...**

*   **خطوات خط الإنتاج المتكامل (Pipeline Steps)**:
    1.  **التحقق الأولي وتوفر التخصص (Crew Gap Check)**: عند استلام مهمة جديدة، يتم التحقق من توفر الوكيل المتخصص في مجلد [Sub_Agent](.agents/Sub_Agent). في حال عدم توفره أو الحاجة لمكتبة خارجية، يتم تفعيل `[github-talent-scout]` للبحث وجلب الحلول مفتوحة المصدر.
    2.  **التصميم الهيكلي (`code-architect`)**: تحديد المعمارية المناسبة ومواقع الملفات البرمجية.
    3.  **التدقيق المعماري الصارم (Devil's Advocate Audit) [CRITICAL STEP]**: قبل كتابة أي كود برمجي، يجب تمزيق خطة التنفيذ (`implementation_plan.md`) باستخدام برومبت "محامي الشيطان"، ويجب إجبار الوكيل على تضمين قسم `[UNINTENDED SIDE-EFFECTS & LIFECYCLE HAZARDS]` لضمان عدم وجود ثغرات في التصميم.
    4.  **الكتابة البرمجية والتنفيذ (`android-kotlin-pro` / `jetpack-compose-ui` / `offline-sync-db`)**: كتابة الكود وبناء الواجهات وقواعد البيانات محلياً.
    5.  **المراجعة وضمان الجودة (`code-reviewer-quality` / `performance-optimizer`)**: فحص الكود للأمان، الأداء، والتوافق مع المعايير.
    6.  **الفحص والأتمتة**: ينفّذ Claude Code الاختبارات الآلية ويصدر الاعتماد وفق `[C-21]`.
*   **التسجيل في الـ Logs**: يلتزم العميل الرئيسي في نهاية كل دورة عمل بتلخيص أسماء الـ Sub-agents الذين ساهموا في التعديل وأدوارهم المحددة التي قاموا بلعبها لتوفير الشفافية الكاملة للمستخدم.


## 8. سجل التعلم والتحسين الذاتي لفريق الوكلاء (Agent Learning & Optimization Log)

تفعيلاً لدور الوكيل المختص بمراقبة وضبط أداء الفريق (`agent-optimizer`)؛ يُمنع كتابة أو تخزين الدروس المستفادة هنا لمنع تضخم حجم ملف القواعد بشكل مفرط.
يسجّل المنسّق القرارات والدروس في المذكرة المختصة داخل Brain المحلي.
---

## 9. نظام الخطافات التلقائية وقواعد التشغيل (System Hooks)

* **الالتزام بالخطافات:** يجب على جميع الوكلاء الالتزام التام بالتعليمات، والمحفزات، والوكلاء المسؤولين، وطريقة العمل المحددة في دليل الخطافات التلقائية المرفق بملف [HOOKS_GUIDE.md](HOOKS_GUIDE.md).
* **التفعيل التلقائي الفوري:** بمجرد قيام المستخدم بكتابة أي محفز (مثل "بسم الله"، "تم بنجاح"، "قم بالاختبار"، "حدث خطأ/Crash"، "تحديث المكتبات"، "ابدأ ميزة"، "تطوير ميزة"، "تصحيح مسار"، "تعديل البرومبت")، يتم تفعيل خطاف العمل المعني والوكيل المخصص له فوراً وتنفيذ كامل الإجراءات المحددة بالدليل دون الحاجة لطلب إضافي.

##10.# قاعدة للحد من تشغيل الأوامر الطرفية (Shell Commands Rule):
- يُمنع تماماً تشغيل أي أمر طرفي خارجي (مثل run_command أو تنفيذ سكريبتات Python) إلا إذا طلب المستخدم ذلك صراحةً.
- يجب الاعتماد الكامل على أدوات القراءة والبحث الداخلية الصامتة (مثل أدوات lean-ctx) لمعاينة وفحص الملفات والكود.

## 11. اتجاه واجهة المحرر البرمجي وحقول الكتابة (Editor Area RTL Rule)
* يجب أن تدعم كافة مساحات وحقول إدخال النصوص والمحررات (Editor Areas / TextFields / Input Fields) اتجاه الكتابة من اليمين إلى اليسار (RTL) بشكل تلقائي وكامل عند إدخال نصوص باللغة العربية، بما في ذلك محاذاة النص والترقيم العربي ومؤشر الكتابة (Cursor)، مع ضمان التوافق مع النصوص ثنائية الاتجاه (BiDi) لمنع تداخل الحروف أو تشوه الكلمات.
* **تنسيق مستندات وتقارير المتابعة (Artifacts / Markdown RTL)**: يجب تغليف كافة مستندات وتقارير المتابعة (مثل walkthrough.md، implementation_plan.md، task.md) أو أي ملفات Markdown مكتوبة باللغة العربية بـ `<div dir="rtl">` في بداية الملف و `</div>` في نهايته لضمان عرضها بشكل سليم RTL في مساحات عرض المحرر (Editor Areas) والمعاينة.

## 12. قواعد البحث البرمجي وتفعيل أدوات الذكاء الاصطناعي (AI & MCP Tools Rule)
* **استدعاء `[github-talent-scout]` التلقائي:** عند الحاجة إلى مكتبة خارجية، أداة أتمتة، أو تعزيز قدرات الفريق بأداة جديدة، يتم تفعيل مهارة `github-talent-scout` للبحث في المستودعات المفتوحة وتقييم الحلول وفق معايير الأمان والنشاط.
* **دعم معيار Model Context Protocol (MCP):** يُفضل دائماً اعتماد الخوادم والأدوات المتوافقة مع معيار MCP لربط الوكلاء ببيئة التشغيل والأدوات الخارجية (مثل أتمتة المتصفح عبر Playwright MCP، وإدارة الملفات والمستودعات).
* **أتمتة الاختبارات عبر Maestro:** يتم اعتماد سكريبتات Maestro كخيار قياسي وأسرع لأتمتة فحص واجهات أندرويد وتدفقات المكفوفين وتكامل أدوات اختبار الأندرويد.
## 13. الالتزام الصارم بالسياق المحقون (Mandatory Context Adherence)
* **قاعدة عدم التجاوز:** يُمنع منعاً باتاً لأي وكيل (خصوصاً وكلاء البرمجة `android-kotlin-pro` و `jetpack-compose-ui`) البدء في توليد أي كود برمجي قبل قراءة ملف `.agents/ACTIVE_CONTEXT_INJECTION.md`.
* **التصريح الإجباري:** يجب على الوكيل أن يُصرح في تفكيره الداخلي (Thought Process) بكيفية تطبيقه للقيود والدروس المذكورة في ملف السياق المحقون لتجنب تكرار أخطاء الماضي (Shortcut Anti-Pattern).

## 14. المعمارية ثنائية الوضع (Dual-Mode Architecture)
* **القاعدة الذهبية:** "شجرة مكونات واحدة، وسلوك متكيف — وليس شاشتين منفصلتين." يُمنع منعاً باتاً استخدام `if (isTalkBackEnabled)` لتفريع وتكرار مكونات الواجهة (Layout Branching).
* **التطبيق الإلزامي:** يجب على وكيل التطوير الالتزام المطلق بجميع تفاصيل التكيف والاختبار المذكورة في الدليل المعماري المرفق [DUAL_MODE_ARCHITECTURE.md](PROJECT_CONTEXT_TEMPLATE.md).

## 15. حماية الميزات المحذوفة (Feature Deletion Memory)
* **قاعدة الاحترام المطلق:** يُمنع منعاً باتاً إعادة إضافة أي مكون واجهة مستخدم (UI Component) أو ميزة (Feature) تم حذفها في الـ Commits السابقة (مثل شريط التشغيل PlayerControlPanel أو الأوامر الصوتية) إلا بطلب صريح ومباشر من المستخدم.
* **الاعتماد على آخر Commit:** يجب دائماً احترام حالة الكود كما هو موجود في آخر نسخة، وعدم افتراض أن اختفاء المكون هو خطأ برمجي يحتاج للاسترجاع (أو بسبب اقتطاع سياق المحادثة).

<div dir="ltr">

## 16. Operating Rules (Scope Guard, Verification & Delegation)

Applies to every agent and CLI harness. Explicit user instructions for a given task override these defaults.

### 16.1. Diagnose-Then-Fix Gate
For broad requests with no single named defect ("audit this", "fix the app", "what is wrong with X"):
1. List every issue with its file and severity, changing nothing.
2. Wait for the user to strike out what should stay, including deliberate style choices.
3. Fix only the approved items.

A single named defect goes straight to a root-cause fix. Confirm first before material scope expansion, new recurring costs, production permission changes, or destructive actions.

### 16.2. Self-Check Loop Before Delivery
Before delivering, compare the work against one concrete yardstick, fix the gaps, and name the yardstick in the Definition of Done summary. Stop after 2 revision rounds and report what remains.
- **Web and landing pages:** Lighthouse plus a mobile screenshot.
- **Reports, PDFs, contracts:** rendered pages against the template, Western numerals (0-9), and A4 print settings.
- **Code:** static checks, then tests in the lane allowed by the testing monopoly.
- **Ad copy and campaigns:** the client's standing rules and platform limits.

### 16.3. Delegation Contract & Parallel Dispatch
- **Five fields in every dispatch to a worker or subagent:** Goal, Context (files or notes), Scope fence (owned paths), Definition of Done (checkable conditions), Escalate when. State the outcome and leave the method to the executor; state the security boundaries and escalation gates explicitly.
- **Parallelism:** Dispatch in parallel only when owned paths do not overlap and no task needs another's result. Finish with one merge step reviewed by the orchestrator. Fleet concurrency limits stay in force.
- **Completion evidence:** Treat a worker's exit code 0 as unproven. Confirm the expected diff or report exists before accepting the run (headless workers have exited 0 with no edits while waiting on their own subagent).

### 16.4. Prompt Evals for Reusable Prompts
Applies to prompts entering `fleet_templates/`, job or SOP notes, or a skill. One-off prompts are exempt.
1. Write pass/fail criteria before the first run.
2. Run the current prompt 10 times on the lowest-cost capable model and record the score.
3. Change one thing and run 10 more.
4. Adopt the change at a lead of 3+ out of 10. Treat a lead of 1-2 as a tie unless it holds across a second 10-run batch. On a tie, keep the shorter prompt.
5. Record both scores and the model in the job note.

Run evals on sample inputs only: read-only access, no client sends, no live-spend accounts.

### 16.5. Rule Hygiene
- **Positive form:** Write new rules as a trigger plus the action to take (e.g. "Batch file reads"). Keep `NEVER` for security, financial, and legal boundaries.
- **Placement:** This file holds what applies across most sessions. Task-specific lessons go to job or SOP notes, or the client note.
- **Freshness:** When a change makes a stored fact stale (metric, price, version, tool path), update or remove that fact in the same change.

</div>

## 17. Fleet Governance and Privacy

- **[C-21]** Claude Code owns automated testing and final approval. Worker evidence and static checks feed that gate. Label failover reviews [PROVISIONAL] until Claude verifies them.
- **[C-78]** Assign disjoint ownership in batches of at most 4 files. Launch Antigravity workers sequentially from the same Windows session.
- **[C-96]** An authorized browser worker supplies reproducible browser evidence for review. Claude Code records the final verdict.
- **[C-107]** Open the Brain home and one relevant master note. The boot ceiling is 3 files and 25 KB. Split Arabic notes over 300 lines. Only the designated orchestrator records the session block and one PILOT line.
- **[C-115]** Mask personal information in all frames of a video before export. Check source clips, overlays, captions, and the rendered output.
- **[C-116]** Use the runtime's Umm al-Qura calendar data through Intl.DateTimeFormat where available. Declare the supported range and verify calendar boundary dates.
- **[C-117]** Build deployment bundles without local dependency caches such as node_modules. Reinstall dependencies from the lockfile in the target environment.
- **[C-118]** Use the test harness app, screen, and browser fixtures for interactions. Use stable selectors and verify print media separately from interactive styles.
- **Hook 33.** Follow the five-gate review in [PROMPT_FLEET_REFACTORING.md](PROMPT_FLEET_REFACTORING.md).

</div>
