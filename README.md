# Cinematic Animation Studio — new independent Blender edition

The new [animation-studio](animation-studio/SKILL.md) is intended for original block-character cinematic shorts, not the measured legacy Roblox story format. It combines live facial acting, reusable cast, lighting, camera, environment staging, local GLB intake, previews, collision checks and final assembly. No subscription is needed for the procedural path. See [validation results](animation-studio/tests/RESULTS.md) and [provider setup](animation-studio/providers/higgsfield.md).

Install by copying the **entire** `animation-studio/` directory into your agent's skills directory as `cinematic-animation-studio/`. For OpenCode use `.opencode/skills/cinematic-animation-studio/`; for Codex use its project skill directory (typically `.agents/skills/cinematic-animation-studio/`). Alternatively tell the agent to read `animation-studio/SKILL.md` and `AGENTS.md` in this repository. Keep scripts and vendor dependencies together.

    cd animation-studio
    python scripts/studio.py init ../my_episode
    python scripts/studio.py validate ../my_episode
    python scripts/studio.py prepare ../my_episode
    python scripts/studio.py render ../my_episode --mode stills --width 360 --samples 8

For approved complete previews and final output, follow the skill workflow. The old two editions below remain available; their measured pacing and render assumptions are not universal cinematic rules.

**النسخة الجديدة:** لو عايز شخصيات مكعبة أصلية بتعبيرات وجه متحركة وإضاءة سينمائية، استخدم فولدر `animation-studio` بالكامل. مش لازم اشتراك؛ فيه بناء محلي واستيراد GLB، وHiggsfield اختياري بعد التحقق من الاتصال والتكلفة. النسختين القدام موجودين زي ما هما للستايل الخاص بيهم.

---

# in-this-town: نسختين للسكيل — اقرأني الأول

فيه نسختين من نفس السكيل، نفس الأرقام بالظبط (اللي اتقاست من ٥٠ فيديو)، ونفس الكابشنز والـbeat sheet والتشيك. الفرق الوحيد هو **إزاي بنرندر**.

| | `in-this-town-shorts/` | `in-this-town-shorts-blender/` |
| --- | --- | --- |
| المحرك | Roblox Studio (المحرك الحقيقي) | Blender 4.2+ (EEVEE) |
| الشخصيات | بتتبني في Studio بـ Luau من أرقام الكاتالوج | ٣٣ شخصية جاهزة جوّه الفولدر، بهندسة روبلوكس الحقيقية |
| محتاج إيه | Roblox Studio مفتوح، وحساب | مفيش نت ولا حساب — Blender بس |
| الحجم | ١٦٥ كيلو | ٦٤ ميجا (الكاست هو اللي واخد المساحة) |
| الشكل | اللعبة نفسها | قريب جدًا منها؛ الإضاءة متعمولة بالإيد |

فرق تاني مقصود في نسخة البليندر: **عمق الميدان** بيتغيّر حسب حجم اللقطة (blur في الخلفية على المتوسط والقريب، وصفر على الواسع) زي جدولهم، ونسخة Studio مالهاش DoF خالص زي ما اتقاس من الفيديوهات. الجدول الكامل للفروق جوّه `in-this-town-shorts-blender/SKILL.md` في أول الملف.

**امتى تستخدم إيه:**

- عايز **أقرب شكل للعبة**، وعندك Studio شغال → `in-this-town-shorts/`.
- عايز **تشتغل من غير Roblox خالص** (أوفلاين، أو على ماك/لينكس)، أو عايز الكاست الـ٣٣ جاهز من غير ما تبني حد → `in-this-town-shorts-blender/`.
- عايز **تضيف/تعدّل شخصية** → النسخة البليندر فيها الكود والوصفات، بس إعادة البناء محتاجة Roblox مثبّت على ويندوز.

كل نسخة سكيل مستقلة: فولدرها فيه `SKILL.md` ومراجعها وسكربتاتها. متحطّش الفولدر الكبير ده كله في مجلد السكيلز — انسخ النسخة اللي عايزها بس.

**التركيب:** انسخ فولدر النسخة إلى `<مشروعك>/.opencode/skills/<الاسم>/` أو `~/.config/opencode/skills/<الاسم>/`.

**ملف واحد لكل نسخة:** `in-this-town-shorts.md` و `in-this-town-shorts-blender.md`. الاتنين يشتغلوا كسكيل مسطّح لو حطيتهم في مجلد السكيلز. نسخة البليندر **مش جوّاها الكاست** (٦٤ ميجا مش هتدخل ملف markdown) — لو هترندر، خد الفولدر.

**الأبحاث:** الأرقام كلها من دراسة كاملة في فولدر `research/` (الـPDF النهائي، وCSV بـ٢٩ فيديو، ومونتاجين). ملخصها والأرقام اللي اتشالت منها في `references/research.md` جوّه كل نسخة.

**الترخيص:** نصوص السكيل MIT. الكود اللي في `in-this-town-shorts-blender/vendor/` من مشروع Town Story Engine (MIT، النص في `vendor/LICENSE`)، والكاست مبني من meshes وهدوم روبلوكس — دي ملك روبلوكس وصنّاعها، بتُستخدم بترخيص روبلوكس مش بتترخّص مننا. التفاصيل في `vendor/NOTICE.md`.

---

# in-this-town: two editions of one skill

Same measured numbers, same captions, same beat sheet, same QA. Only the render route changes.

| | `in-this-town-shorts/` | `in-this-town-shorts-blender/` |
| --- | --- | --- |
| Renderer | Roblox Studio, the real engine | Blender 4.2+, EEVEE |
| Characters | built in Studio from catalogue ids in Luau | 33 baked characters included, real Roblox geometry |
| Needs | a Studio session and an account | Blender only, offline |
| Size | 165 KB | 64 MB (the cast is the weight) |
| Look | the engine itself | very close; the light is hand-built |

One more deliberate difference: the Blender edition uses **depth of field by shot size** (background blur on mediums and close-ups, none on wides) from their look table, while the Studio edition keeps the measured no-DoF rule. The full divergence table is at the top of `in-this-town-shorts-blender/SKILL.md`.

**Which to use:**

- Closest to the game, with Studio available: `in-this-town-shorts/`.
- Offline, on macOS or Linux, or you want the 33 ready characters: `in-this-town-shorts-blender/`.
- Changing a character: the Blender edition carries the recipes and the build code, but rebuilding needs a Roblox install on Windows.

Each edition is a self-contained skill folder (`SKILL.md`, `references/`, `scripts/`). Install one edition folder into `<project>/.opencode/skills/<name>/` or `~/.config/opencode/skills/<name>/`; do not drop this whole tree into a skills directory.

**Single-file versions:** `in-this-town-shorts.md` and `in-this-town-shorts-blender.md`, each valid as a flat skill. The Blender bundle does not carry the cast; use the folder for renders.

**The research:** every number comes from a full-sample study in `research/` at the root: the final PDF, the 29-video CSV and two frame montages. `references/research.md` in each edition summarises it and names the claims it withdrew.

**Licence:** skill text MIT. The code under `in-this-town-shorts-blender/vendor/` is Town Story Engine (MIT, see `vendor/LICENSE`); the cast is built from Roblox meshes and catalogue clothing, which belong to Roblox and their creators and are used under Roblox's terms, not licensed by us. Details in `vendor/NOTICE.md`.
