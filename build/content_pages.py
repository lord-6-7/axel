# -*- coding: utf-8 -*-
HOME = dict(
  lede_en="Android apps in Kotlin, WhatsApp and Telegram bots in Node, websites by hand, and Minecraft add-ons. One person, from the first sketch to the signed build, under the name FLASH Team.",
  lede_ar="تطبيقات أندرويد بـ Kotlin، بوتات واتساب وتيلجرام بـ Node، مواقع بالإيد، وإضافات ماين كرافت. شخص واحد، من أول فكرة لحد الملف الموقّع، باسم FLASH Team.",
  stats=[("08","apps","تطبيق"),("04","bots","بوت"),("25+","add-ons","إضافة"),("15","project pages","صفحة مشروع")],
  steps=[("Ask","اسأل","What should it do, and for whom. The first version is a sentence, not a screen.","يعمل إيه، ولمين. أول نسخة جملة، مش شاشة."),
         ("Build","ابنِ","A working build you can hold, not a mockup. Installed on the phone, before it is pretty.","نسخة تشتغل وتقدر تمسكها، مش موك أب. بتركب على الموبايل قبل ما تبقى حلوة."),
         ("Break it","اكسرها","Edge cases, empty states, a slow connection, a hundred messages a minute. Then fix what fell over.","حالات غريبة، شاشات فاضية، نت بطيء، مية رسالة في الدقيقة. وبعدين صلّح اللي وقع."),
         ("Ship","نزّل","Signed, versioned, documented. Same key every time, so an update installs over the old one.","موقّع، برقم نسخة، وموثّق. نفس المفتاح كل مرة، فالتحديث بيركب فوق القديم.")],
  services=[("Android apps","تطبيقات أندرويد","Kotlin or Java, native, signed. A player, a reader, a chat app, a tool — built for one phone first.","Kotlin أو Java، نيتف، موقّع. مشغّل، قارئ، شات، أداة — معمول لموبايل واحد الأول."),
            ("Bots","بوتات","WhatsApp and Telegram: administration, downloads, plugins, sessions that survive a restart.","واتساب وتيلجرام: إدارة، تحميل، إضافات، وسيشنات بتعيش بعد إعادة التشغيل."),
            ("Websites","مواقع","Hand-written HTML and CSS. Arabic-first, RTL done properly, no framework to keep updating.","HTML وCSS بالإيد. عربي أول، RTL متظبط صح، وبدون فريموورك محتاج تحديث."),
            ("Minecraft add-ons","إضافات ماين كرافت","Bedrock behaviour and resource packs: dimensions, entities, tools, textures, UI.","باكجات سلوك وموارد لبيدروك: أبعاد، كائنات، أدوات، تكستشرات، وUI.")])

ABOUT = dict(
  lede_en="I am Axel. I build the thing, then I use it until it is right.",
  lede_ar="أنا أكسل. ببني الحاجة، وبعدين أستخدمها لحد ما تبقى صح.",
  body_en=["It started with Minecraft. A mod that did not exist, so I wrote it. Then an app, then a bot for a group chat, then another, and at some point the pile was big enough to need a page.",
           "Most of what is here was built for a real person who was going to open it the same night: a music player for a phone with no good ones, a reader for someone who reads novels as PDFs, a chat app for a group of friends, a bot for a group that needed order.",
           "I work alone and I like the whole of it — the layout, the code, the icon, the signature on the APK. Everything ships under FLASH Team. No ads, no accounts, no subscriptions: the apps are black and white because that is the look, not because there is a theme setting."],
  body_ar=["بدأت بماين كرافت. مود مكانش موجود، فكتبته. بعدها تطبيق، وبعدها بوت لجروب شات، وبعدها تاني، وفي لحظة معينة الكومة بقت كبيرة كفاية إنها تحتاج صفحة.",
           "معظم اللي هنا اتعمل لشخص حقيقي كان هيفتحه نفس الليلة: مشغّل موسيقى لموبايل مفيهوش حاجة كويسة، قارئ لواحد بيقرأ روايات PDF، شات لمجموعة صحاب، وبوت لجروب محتاج نظام.",
           "بشتغل لوحدي وبحب الحاجة كلها — التصميم، الكود، الأيقونة، والتوقيع على الـ APK. كله بينزل باسم FLASH Team. بدون إعلانات، بدون حسابات، بدون اشتراكات: التطبيقات أبيض وأسود عشان ده الشكل، مش عشان فيه إعداد ثيم."],
  facts=[("Based in","المكان","Egypt","مصر"),("Ships as","بيتعمل باسم","FLASH Team","FLASH Team"),
         ("Code lives at","الكود على","github.com/lord-6-7","github.com/lord-6-7"),
         ("Building since","بيشتغل من","2026","٢٠٢٦"),("Works alone","شغل فردي","100%","١٠٠٪")])

USES = dict(
  lede_en="What the work is actually made of. Nothing here is on the page because it looks good in a list.",
  lede_ar="الحاجة اللي الشغل معمول منها فعلاً. مفيش حاجة هنا مكتوبة عشان تبان حلوة في ليستة.",
  groups=[("Phone and build","الموبايل والبناء",["Kotlin · Jetpack Compose","Java · Android SDK","Gradle, with GitHub Actions for signed builds","A phone as the test device, always"]),
          ("Bots","البوتات",["Node 20+","Baileys v7 for WhatsApp, WIRE where it is not enough","A plugin folder and a .reload command","PM2 on a panel with no shell"]),
          ("Data","البيانات",["Firebase Realtime Database with locked rules","SQLite for anything that fits on one device","JSON files when a database is overkill"]),
          ("Web","الويب",["Hand-written HTML, CSS and JS","Self-hosted fonts, no CDN","GitHub Pages for static sites"]),
          ("Design","التصميم",["Instrument Serif and IBM Plex Mono","Amiri and IBM Plex Sans Arabic for Arabic","Pure black #000 and white #fff, grey for secondary text only","SVG drawn by hand, no icon packs"]),
          ("Minecraft","ماين كرافت",["Bedrock 1.26 behaviour and resource packs","@minecraft/server 2.x scripts","JSON UI for menus","One namespace, one icon, one set of UUIDs per pack"])])

CONTACT = dict(
  lede_en="Tell me what you want built. A sentence is enough to start.",
  lede_ar="قولي عايز تبني إيه. جملة كفاية للبداية.",
  links=[("WhatsApp channel","قناة واتساب","Updates and new builds","تحديثات ونسخ جديدة"),
         ("GitHub","جيتهاب","lord-6-7","lord-6-7"),
         ("Everything else","أي حاجة تانية","Ask in the channel","اسأل في القناة")])

COLOPHON = dict(
  lede_en="How this site is made. No page builder, no theme, no framework.",
  lede_ar="الموقع ده معمول إزاي. بدون بيج بيلدر، بدون ثيم، بدون فريموورك.",
  items=[("Type","الخطوط","Instrument Serif for the display lines, IBM Plex Mono for the labels, Inter for reading. In Arabic the display swaps to Amiri and the text to IBM Plex Sans Arabic. All five are self-hosted as woff2 — the page loads no font from anywhere else.","Instrument Serif للعناوين، IBM Plex Mono للّيبلز، وInter للقراية. في العربي العناوين بتبقى أميري والنص IBM Plex Sans Arabic. الخمسة مستضافين محلياً كـ woff2 — الصفحة مبتجيبش خط من أي مكان."),
         ("Colour","الألوان","Two. Black #0a0a0a and paper #f6f5f2, inverted in dark mode. Grey is a mix, not a third colour. There is no accent, on purpose.","اتنين. أسود #0a0a0a وورق #f6f5f2، بيتعكسوا في الوضع الغامق. الرمادي خليط مش لون تالت. ومفيش لون مميز، بقصد."),
         ("Code","الكود","Hand-written HTML and CSS, about 40 KB of it, plus one JavaScript file for language, theme and the reveal. No build step: what is in the repo is what the browser gets.","HTML وCSS بالإيد، حوالي ٤٠ كيلو، وملف JavaScript واحد للغة والثيم والظهور. بدون خطوة بناء: اللي في المستودع هو اللي المتصفح بياخده."),
         ("Arabic","العربي","Not a translation layer. The layout flips to RTL, the display face changes, line-height opens up, and the letter-spacing that suits Latin caps is switched off.","مش طبقة ترجمة. التصميم بيتقلب RTL، خط العناوين بيتغير، ارتفاع السطر بيزيد، والتباعد اللي بينفع للحروف اللاتينية بيتقفل."),
         ("The mark","الشعار","A crest: a dragon above the AXEL wordmark, FLASH TEAM in small caps under it — drawn as vector paths, black and white only. Where the space is small the AX monogram stands alone: the nav and the favicon.","ختم: تنين فوق اسم AXEL وتحته FLASH TEAM بحروف صغيرة — مرسوم كمسارات فيكتور، أبيض وأسود بس. ولما المساحة تبقى صغيرة بيقف رمز AX لوحده: في الناف بار والأيقونة."),
         ("Hosting","الاستضافة","Static files on GitHub Pages. No server, no database, nothing to keep alive.","ملفات ستاتيك على GitHub Pages. بدون سيرفر، بدون قاعدة بيانات، ومفيش حاجة محتاجة تتشغل.")])
