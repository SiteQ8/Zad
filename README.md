<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="Zad">
  </picture>
</p>
<!-- /logo -->

# Zad

An index of cybersecurity tools and places to learn, arranged by what you came to do instead of by the alphabet. Pick one of twelve paths, from starting out to governance or hardware, and you get a short list to begin with and the rest of its tools below. The page works in English and Arabic.

Open it at [siteq8.github.io/Zad](https://siteq8.github.io/Zad/).

![The twelve paths on the Zad page](about/shot-en.webp)

The path for beginners also has an order to work in, because the hardest part of starting is knowing what to do second.

## How the links are checked

Every Sunday a workflow looks up each repository on GitHub and opens each site, then publishes the page again. A repository is described by the date of its last push:

| State | Meaning |
| --- | --- |
| maintained | changed within 6 months |
| quiet | changed within 2 years |
| dormant | nothing for more than 2 years |
| stopped | archived by its owner |

A renamed repository is followed to its new name. One that cannot be found is left off the page. A project that has stopped is taken out of the short lists, and where a replacement exists its entry names it.

A site can answer, move, refuse automated checks or return an error of its own. Refusing a script does not mean a site has closed, so those stay with a note. An entry leaves the page only when three checks in a row find no page there or get no answer.

Whatever is left out is named in the log of the run.

## Building it

```
GITHUB_TOKEN=your_token python3 scripts/build.py
python3 scripts/build_site.py
```

The first command does the checking and writes `data/catalog.json`. Add `--strict` to stop at the first problem. The second puts the result and the words into `src/index.template.html` and writes `index.html`. It stops if an entry has no note in one of the languages, or if an Arabic note contains a Latin word.

Change the words in `data/` and the page in `src/`, not in `index.html`. The second command alone is enough to show a corrected note.

## Adding an entry

Add a tool to `data/seed.py` or a site to `data/web.py`, and its Arabic note to `data/notes.ar.json` or `data/notes-web.ar.json`. Write the note for someone who has never used it. Suggestions are welcome as an issue.

<div dir="rtl">

## زاد بالعربية

فهرس لأدوات الأمن السيبراني ومواقع تعلمه مرتب بحسب ما جئت لأجله، تختار فيه واحدا من اثني عشر مسارا فتظهر لك قائمة قصيرة تبدأ بها، وتحتها بقية أدوات المسار، ومسار البداية وحده فيه خطوات مرتبة لأن أصعب ما في البداية أن تعرف الخطوة الثانية.

يبحث البرنامج كل يوم أحد عن المستودعات على GitHub ويفتح المواقع، ثم ينشر الصفحة من جديد، فيعرف حال كل مشروع من تاريخ آخر تعديل فيه:

| الحالة | معناها |
| --- | --- |
| مستمر | عدل خلال ستة أشهر |
| هادئ | عدل خلال سنتين |
| راكد | لم يعدل منذ أكثر من سنتين |
| متوقف | أوقفه صاحبه |

إذا تغير اسم المستودع تبعه الفهرس إلى اسمه الجديد، وإذا لم يوجد خرج من الصفحة، وما توقف منها يخرج من القوائم القصيرة ويذكر بديله إن وجد، أما الموقع الذي يرفض الفحص الآلي فيبقى ومعه تنبيه، لأن الرفض لا يعني أنه أغلق.

لإضافة أداة أضف سطرا في `data/seed.py` ووصفا عربيا في `data/notes.ar.json` يفهمه من لم يستعملها من قبل.

</div>

<!-- about -->
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Zad is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). The weekly check shows which projects and sites have stopped, so none of them stays in the book’s advice on home labs and practice. It adds:

- Tools for testing applications and their libraries (chapter 9, Application Security and Open Banking)
- Detection and forensics tools that are still maintained (chapter 19, Security Operations, Threat Intelligence and Incident Response)
- The tools of a first home lab, in the order to take them up (chapter 21, People, Culture and Workforce)
- Practice sites and competitions where a reader can try attack and defence lawfully (chapter 21, People, Culture and Workforce)

The [About page](https://siteq8.github.io/Zad/about/) shows where each of these lands in the book.

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

زاد فهرس لأدوات الأمن السيبراني ومواقع تعلمه مرتب بحسب ما جئت لأجله، لمن يبدأ في المجال ولمن يبحث عن أداة بعينها.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

يكشف الفحص الأسبوعي ما توقف من المشاريع والمواقع، فلا يبقى شيء منه في نصائح الكتاب عن المختبر المنزلي وأماكن التدرب.

- أدوات فحص التطبيقات ومكتباتها (الفصل 9، أمن التطبيقات والتطوير الآمن)
- أدوات الكشف والتحقيق التي ما زال أصحابها يطورونها (الفصل 15، الاستجابة للحوادث والتحقيق الرقمي)
- أدوات المختبر المنزلي وبأيها تبدأ (الفصل 19، المسيرة المهنية في أمن المعلومات)
- أماكن التدرب والمسابقات التي يجرب فيها القارئ الهجوم والدفاع دون مخالفة القانون (الفصل 19، المسيرة المهنية في أمن المعلومات)

في [صفحة عن الأداة](https://siteq8.github.io/Zad/about/ar/) موضع كل إضافة من فصول الكتاب.

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT. Each tool carries its own licence, shown in its entry.
