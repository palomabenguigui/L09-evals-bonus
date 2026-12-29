# Hebrew check (A.csv)

hebrew_ok = false in **5** of 20 loops: t1-word-0.2, t1-char-0.4, t2-none-0.0, t4-word-0.4, t4-word-0.2.

## t1-word-0.2

- letters: 419; Hebrew 0.0%, Arabic 96.2%, Latin 3.8%, other 0.0%
- cause: **Arabic**
- Latin words: axophone, axophone

Hebrew step:

```
تقوم هذه الدراسة بفحص تقنية البطريق الفضائي متوسط الحجم في كمان الصاروخ خلال عملية التحول الرقمي. واستنادًا إلى سaxophone الدلفين ذي الـ212 مدفعًا في قطاعي التصنيع والخدمات، نختبر ما إذا كانت المراجعة الرسمية للمحفظة تحسّن نتائج المشاريع. وتشير النتائج إلى أن حوكمة المركبة الفضائية، مقترنةً بالمسؤولية المتقاطعة، تزيد من نجاح التسليم، على عكس الرعاية التنفيذية وحدها التي لا تفعل ذلك (غلاية المرآة). ونناقش الآثار المترتبة على القادة التقنيين، ونقترح إطارًا للحديقة يربط نضج الحوكمة بابتكار الأوركيد والسaxophone.
```

## t1-char-0.4

- letters: 372; Hebrew 0.0%, Arabic 100.0%, Latin 0.0%, other 0.0%
- cause: **Arabic**
- Latin words: none

Hebrew step:

```
تتناول هذه الدراسة كيفية إدماج الشركات متوسطة الحجم لتبنّي التقنيات الناشئة ضمن مسار تحولها الرقمي. واستنادًا إلى مسح أُجري على 212 مديرًا في قطاعي التصنيع والخدمات، نختبر ما إذا كانت عملية رسمية لمراجعة المحفظة تحسّن نتائج المشاريع. وتشير النتائج إلى أن الحوكمة المنظمة، مقرونة بالمسؤولية المشتركة بين الوظائف، ترفع معدل نجاح المشاريع، في حين أن رعاية الإدارة العليا وحدها لا تكفي. ونناقش آثار ذلك على تطوير إطار إداري يربط نضج الحوكمة بالأداء في مجال الابتكار.
```

## t2-none-0.0

- letters: 298; Hebrew 0.0%, Arabic 99.0%, Latin 0.0%, other 1.0%
- cause: **Arabic**
- Latin words: none

Hebrew step:

```
ذهب أورион لوجيستيكس يوم الثلاثاء إلى الإعلان عن نيّته نقل أنظمة مستودعاته إلى منصة سحابية بحلول الربيع المقبل. وتتوقع الشركة أن يقلل هذا التغيير تأخيرات المعالجة ويخفض تكاليف الصيانة. وقالت دانا ويتفيلد، المديرة التقنية، إن النشر سيتم على مراحل، بدءًا من مراكز التوزيع في الشمال. وسيتلقى الموظفون تدريبًا مسبقًا، وقد تعهدت الشركة بأن هذا الانتقال لن يؤثر على أي وظيفة.
```

## t4-word-0.4

- letters: 297; Hebrew 40.4%, Arabic 0.0%, Latin 59.6%, other 0.0%
- cause: **untranslated words (Latin)**
- Latin words: Kettle, Elena, Garden, orchid, saxophone, bicycle, Helix, pillow, banana, glacier, Rocket, Reiner, anchor, pillow, cactus, dolphin, anchor, module, lantern, penguin, Reiner, carpet, puzzle, lantern, compass

Hebrew step:

```
ב-14 מירור 2024, המנהל Kettle Elena Garden orchid saxophone bicycle סקר את Helix pillow banana glacier של המנהל Rocket Reiner. הצוות השלים 38 מתוך 45 משימות שתוכננו, וה-anchor הסתכם ב-1.2 מיליון אירו. הספק pillow cactus לא מסר את dolphin anchor module lantern בזמן, ולכן ה-penguin נדחה. Reiner carpet אישר את המימון puzzle lantern מוקדם יותר, compass את launch violin pancake ליוני.
```

## t4-word-0.2

- letters: 273; Hebrew 68.5%, Arabic 0.0%, Latin 31.5%, other 0.0%
- cause: **untranslated words (Latin)**
- Latin words: Garden, penguin, rocket, violin, Helix, spaceship, penguin, saxophone, time, cannon, spaceship, mirror, kettle

Hebrew step:

```
בתאריך 14 Garden 2024, בחנה מנהלת הפרויקט אלנה מרוב penguin rocket violin את המלאי Helix spaceship penguin יחד עם המנהלת דולפין ריינר. הצוות השלים 38 מתוך 45 משימות מתוכננות, והתקציב עמד על 1.2 מיליון אירו. הספק לא סיפק את מודול האבטחה saxophone time, ולכן cannon נדחה. ריינר spaceship אישרה מוקדם יותר את המימון הנוסף mirror, והשקת kettle צפויה ליוני.
```

---

# Version B: hebrew_ok = false in **4** of 20 loops: t1-none-0.0, t1-char-0.4, t2-word-0.2, t4-word-0.4.

## B / t1-none-0.0

- letters: 27; Hebrew 0.0%, Arabic 18.5%, Latin 81.5%, other 0.0%
- cause: **other (the step did not translate: it returned one Arabic word, "تجريب" = "testing", inside `<translation>` tags)**
- note: the 81.5% Latin is only the letters of the `<translation>` tags, not untranslated text; the French input was correct, and the final text was "Testing"
- Latin words: translation (tag name only)

Hebrew step:

```
<translation>
تجريب
</translation>
```

## B / t1-char-0.4

- letters: 385; Hebrew 0.3%, Arabic 99.7%, Latin 0.0%, other 0.0%
- cause: **Arabic**
- Latin words: none

Hebrew step:

```
הدراسة هذه تبحث في كيفية اعتماد الشركات المتوسطة الحجم لاستراتيجيات التحول الرقمي. وقد أجريت دراسة استقصائية على 212 مديراً في قطاعي التصنيع والخدمات، تكملها مراجعة نوعية للسياسات الرسمية، وتبرز ممارسات حوكمة منظمة. وتشير النتائج إلى أن الحوكمة المنظمة، عند اقترانها بالملكية المشتركة بين الوظائف، ترفع معدل نجاح المشاريع، في حين أن الرعاية التنفيذية وحدها لا تكفي لضمان تنفيذ فعّال. ونقترح تداعيات لتطوير المديرين وإطاراً عملياً يربط نضج الحوكمة بالأداء في مجال الابتكار.
```

## B / t2-word-0.2

- letters: 319; Hebrew 65.8%, Arabic 0.0%, Latin 34.2%, other 0.0%
- cause: **untranslated words (Latin)**
- Latin words: Orion, Logistics, rocket, violin, spaceship, dolphin, saxophone, cannon, chief, technology, spaceship, garden, orchid, saxophone, bicycle

Hebrew step:

```
הודיעה חברת Orion Logistics ביום שלישי כי rocket violin spaceship תעביר את מערכות המחסן שלה אל פלטפורמת dolphin עד האביב הבא. החברה צופה שהשינוי יקצר את זמני העיבוד saxophone ויפחית את תחזוקת cannon. מירור ויטפילד, מנהל הטכנולוגיה (chief technology spaceship), אמר כי ההטמעה תתבצע ב-garden, החל ממרכזי ההפצה orchid. העובדים יקבלו הכשרה מראש, וה-saxophone הבטיח כי אף bicycle לא ייפגע מהמעבר.
```

## B / t4-word-0.4

- letters: 292; Hebrew 48.3%, Arabic 0.0%, Latin 51.7%, other 0.0%
- cause: **untranslated words (Latin)**
- Latin words: Mirror, Elena, Garden, orchid, saxophone, bicycle, Helix, pillow, banana, glacier, Rocket, Reiner, pillow, cactus, ancre, dolphin, penguin, Reiner, carpet, puzzle, lantern, compass, violin, pancake

Hebrew step:

```
ב-14 ב-Mirror 2024, מנהל הקומקום Elena Garden orchid saxophone bicycle בחן את Helix pillow banana glacier, והמנהל הוא Rocket Reiner. הצוות השלים 38 מתוך 45 המשימות המתוכננות, והעוגן עמד על 1.2 מיליון יורו. ספק ה-pillow cactus לא סיפק את מודול ה-ancre dolphin בזמן, ולכן penguin נדחה. Reiner carpet אישר מוקדם יותר את המימון puzzle lantern, ו-compass את השקת violin pancake ליוני.
```
