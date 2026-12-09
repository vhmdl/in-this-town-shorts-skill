# in-this-town-shorts — اقرأني

سكيل لبناء حلقة كاملة من فورمات "in this town": سكربت، خريطة ٢٦ لقطة والطول بيحدده السكربت (بس مش أقل من ٦٠ ثانية)، كابشنز متوقّتة كلمة بكلمة، وطريق كامل من فتح الـplace لحد الـMP4.

كل الأرقام جواها مقيسة من التشريح: ٥٠ فيديو، ٢٢ حساب، ١٠٧٨٣ فريم، وكلام العشرة الكبار بالتوقيت من الصوت. أي حاجة مش مقيسة مكتوب جنبها إنها استنتاج.

## تركّبه فين

فولدر واحد، حطه في واحد من الأماكن دي:

```text
<مشروعك>/.opencode/skills/in-this-town-shorts/
~/.config/opencode/skills/in-this-town-shorts/
```

opencode بيقرا كمان `.claude/skills/` و `.agents/skills/` لو حبيت تحطه هناك.

## إزاي تستخدمه

1. افتح opencode في مجلد المشروع.
2. اكتب طلب عادي زي: `اعمللي حلقة in this town عن ولد مش بيكبر` — السكيل بيتفعّل لوحده من الوصف.
3. أو ناديه بالاسم: `@in-this-town-shorts`.
4. الأجنت بيقرا `SKILL.md` الأول (القواعد العشرة بس)، وبعد كده كل مرجع لما يحتاجه: السكربت، اللقطات، الصوت، الكابشنز، الشخصيات والأماكن، الرندر، والتشيك.

## الملفات

| الملف | فيه إيه |
| --- | --- |
| `SKILL.md` | المدخل: القواعد العشرة بأرقامها وخريطة المراجع. قصير بالقصد |
| `references/formula.md` | كل قاعدة برقمها، والفرق بين أعلى ١٠ والباقي |
| `references/hooks.md` | العشر جمل الافتتاح بالنص، والشكلين، والبنية اللي تحتهم |
| `references/beat-sheet.md` | الـ٢٦ لقطة بالثانية، مع توقيت كل كابشن |
| `references/audio.md` | توقيت الكلمات من الصوت، الجهارة، المزيكا، والوقفات |
| `references/captions.md` | مواصفات الكابشن وسطر الستايل وطريقة التوليد |
| `references/cast-and-places.md` | بناء الشخصيات والوشوش والأماكن والإضاءة |
| `references/render-bridge.md` | من فتح الـplace للـMP4: أوامر الـMCP، حلقة الرندر، وكل عطل معروف وحله |
| `references/qa.md` | قايمة التشيك بأرقام النجاح |
| `references/episode-prompt.md` | البرومبت الجاهز اللي تكتب بيه حلقة جديدة |
| `scripts/captions_ass.py` | بياخد خريطة اللقطات وبيطلع ملف `.ass` + توقيت كل كلمة |
| `scripts/check_episode.py` | بيقيس الـMP4 النهائي على الأرقام ويقولك عدّى ولا لأ |

## تجربة سريعة

```bash
python3 scripts/captions_ass.py --plan assets/beat-sheet-65s.json \
    --ass captions.ass --timings word-timings.json

python3 scripts/check_episode.py --video out/episode.mp4 \
    --ass captions.ass --timings word-timings.json
```

التاني محتاج `ffmpeg` و `ffprobe`. الأول محتاج `python3` بس.

## نسخة ملف واحد

`in-this-town-shorts.md` هو نفس السكيل كله في ملف واحد: تقدر تبعته في شات، أو تحطه في `.opencode/skills/in-this-town-shorts.md` ويشتغل عادي.

## ملاحظة

نص السكيل إنجليزي لأن الأجنت هو اللي بيقراه. الكابشنز نفسها تقدر تطلع عربي: بدّل الخط في `captions.md` لـ Arial أو Tahoma والتوقيت يفضل زي ما هو.

الرندر مش بيحصل هنا: لازم Roblox Studio شغال عندك والنافذة ظاهرة على الشاشة. السكيل بيديك الأوامر والترتيب والأعطال وحلولها.
