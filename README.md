# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> Zad

<!-- film -->
![Ten seconds of Zad: a reader picks the path for beginners and gets five places and tools to start with, then five steps in order with what each of them needs, then every tool on the path and when it was last changed](about/flow.gif)

Say what you want to do or learn, and start from there.

**[Open it](https://siteq8.github.io/Zad/)** | [How it works](https://siteq8.github.io/Zad/about/) | [بالعربية](#زاد-بالعربية)
<!-- /film -->

An index of cybersecurity tools and places to learn, arranged by what you came to do instead of by the alphabet. Pick one of twelve paths, from starting out to governance or hardware, and you get a short list to begin with and the rest of its tools below. The page works in English and Arabic.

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

<!-- film-ar -->
![عشر ثوان من زاد: يختار القارئ مسار البداية فتظهر له خمسة أماكن وأدوات يبدأ بها، ثم خمس خطوات مرتبة لكل منها ما يلزمها، ثم كل أدوات المسار ومتى عدلت كل منها آخر مرة](about/flow-ar.gif)

ما الذي تريد أن تفعله أو تتعلمه؟ ابدأ من هنا.

**[افتحها](https://siteq8.github.io/Zad/)** | [شرحها](https://siteq8.github.io/Zad/about/ar/)
<!-- /film-ar -->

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
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

The home lab and the places to practise in the chapter on people, culture and workforce of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), come from the path for beginners. What the Sunday check finds to have stopped does not stay in its advice.

Zad is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## في كتابي

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

من مسار البداية جاءت أدوات المختبر المنزلي وأماكن التدرب في فصل المسيرة المهنية من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/)، وما يكشف فحص الأحد أنه توقف لا يبقى في نصائح الفصل.

زاد من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT. Each tool carries its own licence, shown in its entry.
