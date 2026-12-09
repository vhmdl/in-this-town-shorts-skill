# in-this-town-shorts-blender — اقرأني

نفس سكيل "in this town" بس **بـ Blender** بدل Roblox Studio: سكربت، خريطة ٢٦ لقطة والطول بيحدده السكربت (بس مش أقل من ٦٠ ثانية)، كابشنز متوقّتة كلمة بكلمة، وكاست ٣٣ شخصية جاهزة بهندسة روبلوكس الحقيقية.

الأرقام كلها هي نفس أرقام نسخة Studio: ٥٠ فيديو متقيسين، نفس الكابشنز، نفس الـbeat sheet، نفس التشيك. اللي اتغيّر طريق الرندر بس.

## تركّبه فين

فولدر واحد، حطه في واحد من الأماكن دي:

```text
<مشروعك>/.opencode/skills/in-this-town-shorts-blender/
~/.config/opencode/skills/in-this-town-shorts-blender/
```

opencode بيقرا كمان `.claude/skills/` و `.agents/skills/` لو حبيت.

## إزاي تستخدمه

1. افتح opencode في مجلد المشروع.
2. اكتب طلب عادي زي: `اعمللي حلقة in this town بـ Blender عن ولد مش بيكبر` — السكيل بيتفعّل لوحده من الوصف.
3. أو ناديه بالاسم: `@in-this-town-shorts-blender`.
4. الأجنت بيقرا `SKILL.md` الأول (القواعد العشرة بس)، وبعد كده كل مرجع لما يحتاجه.

## محتاج إيه

- **Blender 4.2 أو أحدث** (مجاني من blender.org).
- `python3` و `ffmpeg` و `ffprobe` للكابشنز والتشيك.
- **مش محتاج** حساب روبلوكس، ولا Studio، ولا نت.

## الملفات

| الملف | فيه إيه |
| --- | --- |
| `SKILL.md` | المدخل: القواعد العشرة بأرقامها وخريطة المراجع. قصير بالقصد |
| `references/formula.md` | كل قاعدة برقمها، والفرق بين أعلى ١٠ والباقي |
| `references/hooks.md` | العشر جمل الافتتاح بالنص، والشكلين، والبنية اللي تحتهم |
| `references/beat-sheet.md` | الـ٢٦ لقطة بالثانية، مع توقيت كل كابشن |
| `references/audio.md` | توقيت الكلمات من الصوت، الجهارة، المزيكا، والوقفات |
| `references/captions.md` | مواصفات الكابشن وسطر الستايل وطريقة التوليد |
| `references/cast-and-places.md` | الـ٣٣ شخصية، طريق البناء من الـrecipe للـrig، الأماكن، والإضاءة |
| `references/render-bridge.md` | Blender: التركيب، الاستيراد، الكاميرا، EEVEE، حلقة الرندر، وأعطال معروفة |
| `references/qa.md` | قايمة التشيك بأرقام النجاح |
| `references/episode-prompt.md` | البرومبت الجاهز اللي تكتب بيه حلقة جديدة |
| `scripts/captions_ass.py` | بياخد خريطة اللقطات وبيطلع ملف `.ass` + توقيت كل كلمة |
| `scripts/check_episode.py` | بيقيس الـMP4 النهائي على الأرقام ويقولك عدّى ولا لأ |
| `assets/avatars_classic/` | الـ٣٣ شخصية: هندسة + texture جاهزة للاستيراد (حوالي ٦٤ ميجا) |
| `assets/recipes/` | وصفة كل شخصية: لون البشرة، الطول، وأرقام الهدوم والشعر من الكاتالوج |
| `assets/cast_lineup.jpg` | الكاست كله في صورة واحدة |
| `vendor/` | كود بناء الشخصية من صاحب المشروع (MIT) — اقرا `vendor/NOTICE.md` قبل أي نشر |

## تجربة سريعة

```bash
python3 scripts/captions_ass.py --plan assets/beat-sheet-65s.json \
    --ass captions.ass --timings word-timings.json

python3 scripts/check_episode.py --video out/episode.mp4 \
    --ass captions.ass --timings word-timings.json
```

وجوّه Blender:

```python
import sys; sys.path.insert(0, "vendor/blender")
import rbx_import
rig = rbx_import.import_avatar("assets/avatars_classic/red")
```

## نسخة ملف واحد

`in-this-town-shorts-blender.md` فيه النص كله في ملف واحد (المراجع والسكربتات وخريطة اللقطات). **بس الكاست مش جوّاه:** ٦٤ ميجا هندسة مش هتدخل ملف markdown. لو هتشتغل رندر، خد الفولدر كامل.

## ملاحظة

- نص السكيل إنجليزي لأن الأجنت هو اللي بيقراه.
- الشخصيات نفسها مش بتتغيّر: هي مبنية من meshes روبلوكس الحقيقية وهدوم من الكاتالوج، فشكلها شكل اللعبة. اللي بيختلف هو الإضاءة والرندر — قريبين، مش نفس المحرك.
- لو عايز تعدّل شخصية (لون بشرة، هدوم، طول) لازم تعيد بناءها، وده محتاج Roblox مثبّت على ويندوز. الخطوات في `references/cast-and-places.md` القسم ٢.
