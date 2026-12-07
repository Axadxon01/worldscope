# ruff: noqa: E501  (a table of translations reads best one phrase per line)
"""English for the site's own strings, keyed by the Uzbek text the templates are written in (see i18n.py)."""

EN: dict[str, str] = {
    # the frame of every page
    "Bugun": "Today", "Globus": "Globe", "Davlatlar": "Countries", "Sanksiyalar": "Sanctions", "Tahlil": "Analysis",
    "Mening": "Mine", "Kirish": "Sign in", "Profil va Telegram": "Profile and Telegram", "Boshqaruv": "Admin",
    "Chiqish": "Sign out", "Bo'limlar": "Sections", "Asosiy bo'limlar": "Main sections", "Akkaunt": "Account",
    "yangilandi": "updated", "Yangiliklar har 25 daqiqada avtomatik yig'iladi": "News is collected every 25 minutes",
    "Tun / pergament rejimi": "Night / day mode", "Rejimni almashtirish": "Switch mode",
    "WorldScope yangiliklarni o'zi yozmaydi: sarlavha, qisqa matn va havola saqlanadi, to'liq matn manbaning o'zida.":
        "WorldScope does not write the news: it keeps the headline, a short snippet and the link; the full text stays with the publisher.",
    "Xato topdingizmi?": "Found a mistake?", "Til": "Language", "Asosiy qismga o'tish": "Skip to content",
    "WorldScope — dunyo yangiliklari oddiy tilda": "WorldScope — world news in plain words",
    "Dunyo yangiliklari oddiy o'zbek tilida: bugun nima bo'ldi, bizga qanday ta'sir qiladi, davlatlar o'rtasidagi aloqalar globusda, sanksiyalar ro'yxati.":
        "World news in plain words: what happened today, who it affects, ties between countries on a globe, debt and sanctions explained.",
    "Bu bo'lim hozircha faqat o'zbek tilida.": "This section is in Uzbek for now.",
    "AI o'ylayapti…": "AI is thinking…", "Odatda 20–60 soniya": "Usually 20–60 seconds",
    "Napoleon va Kutuzov · 1812 · dunyo siyosati — kuchlar to'qnashuvi": "Napoleon and Kutuzov · 1812 · world politics is a clash of powers",
    "O'tkazib yuborish": "Skip",
    # the front page
    "Qaytganingiz bilan!": "Welcome back!", "Oxirgi tashrifingizdan beri": "Since your last visit",
    "ta muhim voqea": "important stories", "shundan": "of them", "tasi sizni qiziqtirgan mavzularda": "on topics you follow",
    "Yangilari": "New ones are marked", "belgisi bilan.": ".", "Yangi": "New",
    "Bugun dunyoda nima bo'ldi?": "What happened in the world today?",
    "Eng ko'p nashr yozgan voqealar — oddiy tilda, 3 daqiqada.": "The stories most outlets are covering, in plain words, in 3 minutes.",
    "Siz uchun": "For you", "⚙ Qiziqishlarni tanlash": "⚙ Choose interests", "Siz tanlaganlar:": "Your picks:",
    "Bugun siz tanlagan davlat va mavzular bo'yicha yuqoridagilardan boshqa yangi voqea yo'q.":
        "Nothing else new today on the countries and topics you picked.",
    "Sizni qaysi davlatlar va mavzular qiziqtiradi?": "Which countries and topics interest you?",
    "Tanlang — shu yerda faqat siz uchun muhim voqealar chiqadi va keyingi safar nima yangi ekanini aytamiz.":
        "Pick some: only the stories that matter to you will show here, and next time we will tell you what is new.",
    "Tanlash": "Choose", "Dunyo xaritasi": "World map", "To'liq globus →": "Full globe →",
    "Davlatlar o'rtasida hozir nima bo'layotgani. Rasmchani bosing — oddiy tilda tushuntiradi.":
        "What is happening between countries right now. Tap a number for a plain explanation.",
    "Istalgan davlatni bosing — uning boshqa davlatlar bilan barcha aloqalari ochiladi.":
        "Tap any country to see all its ties with other countries.",
    "Bugungi xarita hali tayyorlanmoqda. Hozircha globusda yangiliklarda tez-tez birga tilga olingan davlatlar kulrang chiziq bilan bog'langan. Istalgan davlatni bosing — uning aloqalari ochiladi.":
        "Today's map is still being prepared. For now, grey lines join countries that are often in the news together. Tap a country to see its ties.",
    "Barcha yangiliklar": "All news", "ta voqea · qidirish va saralash": "stories · search and filter",
    "Haftalik test": "Weekly quiz", "5 ta savol: bu hafta dunyoni qanchalik kuzatdingiz?": "5 questions: how closely did you follow the world this week?",
    "Har kuni ertalab Telegramda": "Every morning on Telegram", "Kunning asosiy voqealari —": "The day's main stories —",
    "Ertalabki bildirishnoma": "Morning notification",
    "Har kuni ertalab siz uchun eng muhim voqea — telefoningizga.": "Every morning, the story that matters most to you, on your phone.",
    "🔔 Yoqish": "🔔 Turn on", "Davom etish": "Keep going",
    "Sizni nima qiziqtiradi?": "What interests you?",
    "Bir nechtasini bosing. Keyin bosh sahifada \"Siz uchun\" bo'limida aynan shular chiqadi. Istalgan vaqt o'zgartirasiz.":
        "Tap a few. They will show in \"For you\" on the front page. Change them any time.",
    "Mavzular": "Topics", "Keyinroq": "Later", "Saqlash": "Save",
    "Yangiliklar hali yig'ilmagan": "No news collected yet",
    "Dastur ishga tushganda manbalardan avtomatik yig'adi; bu 1–2 daqiqa oladi. Sahifani biroz kutib yangilang.":
        "The app collects from its sources when it starts; this takes 1–2 minutes. Wait a moment and reload.",
    # story cards and the story page
    "🇺🇿 Bizga ta'siri:": "🇺🇿 What it means for Uzbekistan:", "manba": "source", "ta manba": "sources",
    "Asl sarlavha va": "Original headline and", "↗ Ulashish": "↗ Share", "Ulashish": "Share",
    "Voqea qanday rivojlandi": "How the story developed", "kun davomida yozildi": "days of coverage",
    "ning aloqalarini globusda ko'rish →": ": ties on the globe →", "Voqea": "Story",
    "Voqea topilmadi": "Story not found",
    "U eskirgan bo'lishi mumkin: sayt yangiliklarni bir hafta saqlaydi.": "It may have expired: the site keeps news for a week.",
    "Bugungi voqealar →": "Today's stories →",
    "WorldScope matnni o'zi yozmaydi: har bir havola asl nashrga olib boradi. Oddiy tildagi qatorlarni AI yozgan va xato qilishi mumkin.":
        "WorldScope does not write the reporting: every link leads to the original outlet. The plain-language lines are written by AI and can be wrong.",
    "Xato topdingizmi? Xabar bering": "Found a mistake? Tell us",
    # the full feed
    "Qidirish: davlat, mavzu, nashr…": "Search: country, topic, outlet…", "Barcha mavzular": "All topics",
    "Ko'rsatish": "Show", "Tozalash": "Clear", "Davlat:": "Country:", "olib tashlash": "remove",
    "davlat sahifasi →": "country page →", "Ko'p tilga olingan davlatlar:": "Most mentioned countries:",
    "Mavzular:": "Topics:", "Voqealar": "Stories", "Har bir xabar alohida": "Every report separately",
    "Bu filtrlar bo'yicha yangilik topilmadi.": "No news matches these filters.", "← Oldingi": "← Previous",
    "Keyingi →": "Next →", "sahifa": "page", "ta": "",
    "6 soat": "6 hours", "24 soat": "24 hours", "2 kun": "2 days", "7 kun": "7 days",
    # tools
    "Tahlil asboblari": "Analysis tools",
    "Chuqurroq bilmoqchi bo'lsangiz — har bir asbob bitta savolga javob beradi.": "Want to go deeper? Each tool answers one question.",
    "Hamma xabarlar: qidirish, mavzu va davlat bo'yicha saralash.": "Every report: search, filter by topic and country.",
    "Ikki davlat": "Two countries", "Ikki davlat o'rtasida nima bo'lyapti va keyin nima bo'lishi mumkin?":
        "What is going on between two countries, and what could happen next?",
    "Xavf indeksi": "Risk index", "Qaysi davlat bilan ishlash xavfliroq? 0 dan 100 gacha ball.":
        "Which country is riskier to do business with? A score from 0 to 100.",
    "Bu kompaniya yoki odam qora ro'yxatdami?": "Is this company or person on a sanctions list?",
    "Qarzlar": "Debt", "Davlat kimga va qancha qarzdor?": "Whom does a country owe, how much, and why did it borrow?",
    "OAV talqini": "Media framing", "Bitta voqeani turli davlatlar gazetalari qanday yozyapti?":
        "How do outlets in different countries tell the same story?",
    "Bashoratlar": "Forecasts", "AI bashoratlari qanchalik to'g'ri chiqdi? O'zingiz ham ovoz bering.":
        "How accurate were the AI's forecasts? Cast your own vote.",
    "AI tahlil": "AI brief", "Tanlagan mavzuingiz bo'yicha manbali qisqa tahlil.": "A short, sourced brief on a topic you choose.",
    "Manbalar": "Sources", "Yangiliklar qayerdan yig'iladi; manba qo'shish va o'chirish.":
        "Where the news comes from; add and remove sources.",
    "Hamkorlarni tekshirish": "Partner screening",
    "Hamkorlaringiz ro'yxatini yuklang — sanksiyalarda bormi, har hafta tekshiramiz.":
        "Upload your list of partners: we check it against sanctions lists every week.",
    "Biznes uchun": "For business",
    # quiz
    "🧩 Haftalik test": "🧩 Weekly quiz", "Bu haftaning testi hali tayyor emas": "This week's quiz is not ready yet",
    # accounts
    "Ro'yxatdan o'tish": "Sign up", "Login": "Username", "Parol": "Password", "Akkaunt yaratish": "Create account",
    "Parol yana bir marta": "Password again", "Login (3–32 belgi)": "Username (3–32 characters)",
    "Parol (kamida 8 belgi)": "Password (at least 8 characters)", "Akkauntingiz bormi?": "Have an account?",
    "Akkauntingiz yo'qmi?": "No account yet?", "Ro'yxatdan o'tish — bepul, 20 soniya": "Sign up: free, 20 seconds",
    "Yangiliklar, globus va tahlillar hammaga ochiq. Akkaunt shaxsiy qismlarni yoqadi: davlat va kompaniyalarni kuzatish, ogohlantirishlar, Telegram dayjesti, AI tahlillarini yaratish.":
        "News, the globe and the analysis are open to everyone. An account adds the personal parts: following countries and companies, alerts, a Telegram digest and making AI analyses.",
    "Bepul. Akkaunt bilan davlat va kompaniyalarni kuzatasiz, o'zgarish bo'lsa ogohlantirish olasiz, Telegramga shaxsiy dayjest ulaysiz va AI tahlillarini yaratasiz.":
        "Free. With an account you follow countries and companies, get an alert when something changes, connect a personal Telegram digest and make AI analyses.",
    "Parolni unutdingizmi? Telegram bog'langan bo'lsa, botga /parol deb yozing; aks holda administratorga murojaat qiling.":
        "Forgot your password? If Telegram is linked, send /parol to the bot; otherwise contact the administrator.",
    "Elektron pochta so'ralmaydi; parolni unutsangiz, Telegram'ni bog'lagan bo'lsangiz, bot orqali tiklaysiz.":
        "No email needed; if you forget your password and have linked Telegram, you can reset it through the bot.",
    # feedback and offline
    "Rahmat! Xabaringiz administratorga yetkazildi.": "Thank you! Your message has reached the administrator.",
    "← Ortga qaytish": "← Go back", "Nima noto'g'ri?": "What is wrong?", "Yuborish": "Send",
    "Noto'g'ri tarjima, xato fakt, ishlamayotgan tugma yoki taklif — hammasi foydali. Qisqa yozing.":
        "A wrong translation, a factual error, a broken button or an idea: all of it helps. Keep it short.",
    "Javob kerak bo'lsa — Telegram yoki email (ixtiyoriy)": "If you want a reply: Telegram or email (optional)",
    "Sahifa:": "Page:", "📡 Internet yo'q": "📡 No internet", "Qayta urinish": "Try again",
    "Ulanish tiklangach, sahifa yangilanadi. Avval ochgan sahifalaringiz internetsiz ham ochiladi.":
        "The page will reload when you are back online. Pages you opened before work offline too.",
    # topics (front-page interests)
    "urush yoki to'qnashuv": "war and conflict", "qurol va armiya": "weapons and armies",
    "davlatlar o'rtasidagi muzokara": "talks between countries", "pul va iqtisod": "money and the economy",
    "savdo: mol sotish va sotib olish": "trade", "gaz, neft va elektr": "gas, oil and power",
    "texnologiya": "technology", "internet xavfsizligi": "cybersecurity", "tabiat va ob-havo": "nature and climate",
    "sog'liq": "health", "odamlar hayoti": "society",
    # my page
    "Mening sahifam": "My page", "🎯 Qiziqishlarim": "🎯 My interests", "Qiziqishlarni o'zgartirish": "Change interests",
    "📬 Telegramda har kuni ertalab olish": "📬 Get it on Telegram every morning",
    # news categories
    "Mojarolar": "Conflicts", "Mudofaa": "Defence", "Diplomatiya": "Diplomacy", "Iqtisodiyot": "Economy",
    "Savdo": "Trade", "Energetika": "Energy", "Texnologiya": "Technology", "Kiberxavfsizlik": "Cybersecurity",
    "Ekologiya": "Environment", "Sog'liqni saqlash": "Health", "Jamiyat": "Society",
    # link kinds on the globe and the map
    "Hamkorlik": "Cooperation", "Savdo / investitsiya": "Trade / investment", "Yordam / moliya": "Aid / finance",
    "Bosim / sanksiya": "Pressure / sanctions", "Mojaro": "Conflict", "Qaramlik": "Dependence", "Raqobat": "Rivalry",
    "Urush": "Conflict", "Muzokara": "Diplomacy", "Yordam": "Aid", "Bosim": "Pressure",
    "📰 Yangiliklarda birga": "📰 In the news together", "Yangiliklarda birga": "In the news together",
    # the globe and map page
    "Bog'liqliklar xaritasi": "Map of ties", "Yig'ish": "Collapse", "Ko'rinish": "View", "Davlat": "Country",
    "Tekis xarita": "Flat map", "— davlatni tanlang —": "— choose a country —",
    "Globusdagi istalgan davlatni bosing yoki ro'yxatdan tanlang — uning boshqa davlatlar bilan barcha aloqalari chiziladi.":
        "Tap any country on the globe or pick it from the list: all its ties with other countries are drawn.",
    "Manbalar: AI xaritalari (30 kun), ikkala davlat birga yozilgan yangiliklar (7 kun) va UN Comtrade savdo statistikasi.":
        "Sources: AI maps (30 days), news mentioning both countries (7 days) and UN Comtrade trade statistics.",
    "Oqim": "Flow", "Eksport": "Exports", "Import": "Imports",
    "Davlatni tanlang: uning tovar savdosi hamkorlar bo'yicha globusda oqim bo'lib chiziladi (UN Comtrade).":
        "Choose a country: its goods trade is drawn on the globe as flows to each partner (UN Comtrade).",
    "Davlatlar rangi": "Colour countries by", "Aloqalar": "Ties", "Vaqt mashinasi": "Time machine",
    "Oldingi xarita": "Previous map", "Xarita sanasi": "Map date", "Keyingi xarita": "Next map", "xarita": "maps",
    "avtomatik": "automatic", "eng yangisi →": "latest →", "Oldingi xaritadan beri": "Since the previous map",
    "ta yangi aloqa": "new ties", "tasi yo'qoldi": "gone", "Yo'qolgan aloqalar": "Ties that disappeared", "Holat:": "As of",
    "Bugungi xarita hali tayyorlanmoqda — u har kuni avtomatik chiziladi. Hozircha yangiliklarda birga tilga olingan davlatlar kulrang chiziq bilan ko'rsatilgan. \"🏳️ Davlat\" tugmasi bilan istalgan davlatning aloqalarini ko'ring.":
        "Today's map is still being prepared; it is drawn automatically every day. For now, grey lines join countries mentioned together in the news. Use \"🏳️ Country\" to see any country's ties.",
    "Bulutchalar": "Bubbles", "O'chirilsa globusda faqat raqamlar va chiziqlar qoladi": "When off, the globe shows only numbers and lines",
    "Yorliqlar": "Labels", "Birga tilga olinish": "Mentioned together",
    "Yuqori ishonch: bir nechta mustaqil manba": "High confidence: several independent sources",
    "O'rta ishonch: bitta ishonchli manba": "Medium confidence: one reliable source",
    "Past ishonch: bir tomonning bayonoti yoki bitta kanal": "Low confidence: one side's statement or a single channel",
    "yuqori ishonch": "high confidence", "o'rta ishonch": "medium confidence", "past ishonch": "low confidence",
    "ta xabarda birga tilga olingan": "reports mention both", "birga tilga olinish": "mentioned together", "yangi": "new",
    "← Ro'yxat": "← List", "Dalillar": "Evidence",
    "\"Tub mantiq\" — AI tahlili, manbalarni o'zingiz ham tekshiring.": "\"Underlying logic\" is AI analysis: check the sources yourself.",
    "Qidirilmoqda…": "Searching…", "Tarmoq xatosi, qayta urinib ko'ring.": "Network error, please try again.",
    "aloqalari →": "ties →", "UN Comtrade'dan olinmoqda… (birinchi marta 10–20 soniya)": "Fetching from UN Comtrade… (10–20 seconds the first time)",
    "Comtrade hozir javob bermadi, birozdan keyin qayta urinib ko'ring.": "Comtrade did not answer; try again shortly.",
    "Bu davlat so'nggi yillar uchun UN Comtrade'ga ma'lumot bermagan.": "This country has not reported recent years to UN Comtrade.",
    "eksport": "exports", "import": "imports", "jami": "total", "Chiziq qalinligi — savdo hajmi.": "Line width shows trade value.",
    "mlrd $": "bn $", "mln $": "m $", "ming $": "k $",
    "AI tahlili": "AI analysis", "yangiliklar": "news", "savdo statistikasi": "trade statistics",
    # countries page
    "Bitta davlat haqida hammasi bir sahifada: xavf indeksi, asosiy raqamlar, qarz, sanksiyalar, savdo hamkorlari, AI xaritasidagi aloqalari, ikki davlat tahlillari, bashoratlar va so'nggi yangiliklar.":
        "Everything about one country on one page: risk index, key figures, debt, sanctions, trade partners, ties on the AI map, two-country analyses, forecasts and recent news.",
    "Qudratli davlatlar": "Major powers", "O'rta davlatlar": "Middle powers", "Rivojlanayotgan davlatlar (3-dunyo)": "Developing countries",
    "qudratli": "major power", "o'rta kuch": "middle power", "rivojlanayotgan": "developing",
    "Xavf": "Risk", "Kuzatilmoqda": "Following", "Kuzatish": "Follow",
    "Asosiy raqamlar": "Key figures", "Jahon banki": "World Bank", "eski ma'lumot": "old data",
    "Raqamlar hali kelmadi — sahifani birozdan keyin yangilang.": "The figures have not arrived yet; reload in a moment.",
    "batafsil →": "details →", "Qarz": "Debt",
    "Jahon banki ma'lumotlari yuklanmoqda — birozdan keyin yangilang.": "Loading World Bank data; reload in a moment.",
    "Jahon bankida bu davlat qarzi haqida ma'lumot yo'q.": "The World Bank has no debt data for this country.",
    "ro'yxat →": "list →",
    "ta kompaniya yoki odam (shu davlatdagi manzil yoki fuqarolik bilan) xalqaro qora ro'yxatlarda turibdi:":
        "companies or people (with an address or citizenship here) are on international sanctions lists:",
    "Bu davlatning o'ziga sanksiya qo'yilgan degani emas. Faqat bu yerdagi hamkorni tekshirib ko'rish kerakligini bildiradi.":
        "This does not mean the country itself is under sanctions. It means a partner here is worth checking.",
    "Ro'yxatlarda bu davlatga bog'langan yozuv yo'q (yoki ro'yxatlar hali yuklanmagan).":
        "No list entries are tied to this country (or the lists have not loaded yet).",
    "Savdo hamkorlari": "Trade partners", "globusda →": "on the globe →",
    "Bu davlat UN Comtrade'ga so'nggi yillar uchun ma'lumot bermagan.": "This country has not reported recent years to UN Comtrade.",
    "Comtrade ma'lumotlari yuklanmoqda — birozdan keyin yangilang.": "Loading Comtrade data; reload in a moment.",
    "Kim ko'p yozmoqda": "Who is writing most", "so'nggi 7 kun": "last 7 days",
    "OAV talqinini solishtirish →": "Compare media framing →", "Ma'lum lagerlardan xabar topilmadi.": "No reports from the tracked media camps.",
    "Boshqa davlatlar bilan aloqalari": "Ties with other countries", "Globusda katta qilib ko'rish →": "See it large on the globe →",
    "Ikki davlat tahlillari": "Two-country analyses", "Bashoratlar hisobi →": "Forecast record →",
    "So'nggi voqealar": "Recent stories", "So'nggi bir haftada bu davlat haqida xabar yig'ilmagan.": "No reports on this country in the past week.",
    "Har yili nima uchun qarz olingan →": "Why it borrowed, year by year →",
    # key figures (World Bank)
    "YaIM": "GDP", "Aholi jon boshiga YaIM": "GDP per person", "Aholi": "Population", "Harbiy xarajat": "Military spending",
    "Tashqi savdo / YaIM": "Trade / GDP", "Pul o'tkazmalari / YaIM": "Remittances / GDP",
    # media camps
    "Rossiya OAV": "Russian media", "G'arb OAV": "Western media", "Xitoy davlat OAV": "Chinese state media",
    "O'zbekiston OAV": "Uzbek media", "Markaziy Osiyo va Kavkaz OAV": "Central Asian and Caucasus media", "Turkiya OAV": "Turkish media",
    "Arab va Fors ko'rfazi OAV": "Arab and Gulf media", "Eron davlat OAV": "Iranian state media", "Hindiston OAV": "Indian media",
    "AQSH davlat radiolari (RFE/RL, VOA)": "US state broadcasters (RFE/RL, VOA)", "Rossiya mustaqil OAV (xorijda)": "Independent Russian media (in exile)",
    # forecast states
    "kutilmoqda": "pending", "amalga oshdi": "came true", "amalga oshmadi": "did not happen", "qisman": "partly",
    "aniq emas": "unclear",
    # risk index
    "Siyosiy barqarorlik": "Political stability", "Boshqaruv sifati": "Quality of governance", "Qarz yuki": "Debt burden",
    "Iqtisodiy holat": "Economic conditions", "Ro'yxatdagi kompaniyalar": "Listed companies",
    "Yangiliklarda mojaro": "Conflict in the news", "past": "low", "o'rtachadan past": "below average", "o'rta": "medium",
    "yuqori": "high", "juda yuqori": "very high", "ma'lumot yetarli emas": "not enough data",
    # debt page
    "Davlatning tashqi qarzi qanday o'sgani, har yili nima uchun qarz olingani, kimdan qarz olgani va qarzdan keyin mamlakat ichida nima o'zgargani.":
        "How a country's external debt grew, why it borrowed each year, whom it borrowed from and what changed at home afterwards.",
    "Qarz qanday o'sdi": "How the debt grew",
    "Raqamli belgilar — qarz eng ko'p o'sgan yillar. Ularning sababi pastda.":
        "The numbered pins mark the years the debt grew most. Their reasons are below.",
    "Har yili nima uchun qarz olindi": "Why it borrowed, year by year",
    "Faqat hujjatlangan ma'lumot: qaysi kreditorga qarz ko'paygani (Jahon banki IDS), XVF krediti va o'sha yili tasdiqlangan Jahon banki kreditlarining rasmiy maqsadi. Ikki tomonlama kreditorlar va obligatsiyalar maqsadni bu yerda e'lon qilmaydi.":
        "Documented facts only: which creditors were owed more (World Bank IDS), IMF credit, and the stated objective of World Bank loans approved that year. Bilateral lenders and bondholders do not publish a purpose here.",
    "raqamlardan": "from the figures", "yangiliklardan": "from the news", "umumiy bilim, manbasiz": "general knowledge, no source",
    "Qarz ko'paygan kreditorlar:": "Lent more:", "Qaytarilgan:": "Repaid:", "XVF krediti:": "IMF credit:",
    "XVF odatda to'lov balansi qiyinlashganda qarz beradi.": "The IMF usually lends when a country's balance of payments is under strain.",
    "Jahon banki shu yili tasdiqlagan kreditlar:": "World Bank loans approved that year:", "Rasmiy maqsad:": "Stated objective:",
    "Bu yil uchun hujjatlangan sabab topilmadi: o'zgarish xususiy sektor qarzidan yoki maqsadini e'lon qilmaydigan kreditorlardan bo'lishi mumkin.":
        "No documented reason for this year: the change may come from private-sector debt or from lenders that do not publish a purpose.",
    "Har bir katta yil uchun qisqa izohni AI tahlili yozadi (pastdagi tugma).": "The AI analysis (button below) adds a short explanation for each big year.",
    "Qarz dinamikasi": "Debt over time", "Avval": "Then", "Hozir": "Now", "Trend": "Trend",
    "Kimga qarzdor": "Who it owes", "davlat qarzi": "public debt", "davlat": "country", "xalqaro tashkilot": "international lender",
    "obligatsiyalar": "bonds", "Davlat nomini bossangiz, ikki davlat munosabati tahlili ochiladi.": "Tap a country's name to open the two-country analysis.",
    "Jahon bankining qarz statistikasi (IDS) faqat past va o'rta daromadli davlatlarni qamraydi; bu davlat bo'yicha kreditorlar taqsimoti yo'q.":
        "The World Bank's debt statistics (IDS) cover only low- and middle-income countries; there is no creditor breakdown for this one.",
    "Mamlakat ichida nima o'zgardi (raqamlar)": "What changed at home (figures)", "Soha": "Area", "Ko'rsatkich": "Indicator",
    "yaxshilangan": "improved", "yomonlashgan": "worsened", "aralash": "mixed",
    "Manba: Jahon banki (WDI, Worldwide Governance Indicators). Ko'rsatkichlarning o'zgarishi qarzning o'zidan bo'lishi shart emas: AI tahlili buni alohida baholaydi.":
        "Source: World Bank (WDI, Worldwide Governance Indicators). A change in these indicators is not necessarily caused by the debt; the AI analysis weighs that separately.",
    "AI tahlilni yangilash": "Refresh the AI analysis", "AI tahlil: qarz nima uchun olindi va nima o'zgardi": "AI analysis: why it borrowed and what changed",
    "Yangiliklar qidirilmoqda va AI tahlil yozmoqda: 30–90 soniya…": "Searching the news and writing the analysis: 30–90 seconds…",
    "AI tahlili hozircha mavjud emas — tez orada qayta urinib ko'ring. Pastdagi raqamlar va yangiliklar baribir ko'rinadi.":
        "AI analysis is not available right now; try again soon. The figures still show.",
    "o'rtacha": "moderate", "qarz xavfi:": "debt risk:", "Qarzdan keyin sohalar bo'yicha": "After the borrowing, area by area",
    "Ma'lumot topilmadi.": "No information found.", "Qarz pullari nimaga ketdi": "What the borrowed money went to",
    "Kreditorlar nimani ko'zlaydi": "What the lenders want", "Xabar qilingan muammolar": "Reported problems",
    "Bular manbalarda xabar qilingan ma'lumotlar; sud qarori bo'lmasa, ayblov isbotlangan deb hisoblanmaydi.":
        "These are reported in the sources; without a court ruling, an allegation is not proven.",
    "Nimani kuzatish kerak": "What to watch", "ta yangilik ko'rib chiqildi.": "news items reviewed.",
    "Qarz va ko'rsatkichlar birga o'zgarishi ular orasida sabab-oqibat borligini isbotlamaydi.":
        "Debt and indicators moving together does not prove one caused the other.",
    "Davlatni tanlang": "Choose a country", "Masalan: O'zbekiston, Pokiston, Shri-Lanka, Keniya yoki Argentina.":
        "For example: Uzbekistan, Pakistan, Sri Lanka, Kenya or Argentina.",
    "Oxirgi tahlillar:": "Recent analyses:", "Jahon banki kreditlari va loyihalari": "World Bank loans and projects",
    "Loyiha": "Project", "Maqsad": "Purpose", "Summa": "Amount", "Holat": "Status",
    "Jahon banki ma'lumotlarini hozir olib bo'lmadi, birozdan keyin qayta oching.": "Could not reach the World Bank just now; reopen the page shortly.",
    # debt series, outcome indicators and areas
    "Tashqi qarz, jami": "External debt, total", "Davlat va davlat kafolatlagan qarz": "Public and publicly guaranteed debt",
    "Tashqi qarz / YaMD": "External debt / GNI", "Yillik qarz to'lovi": "Annual debt service", "XVF kreditlari": "IMF credit",
    "Asosiy kapitalga investitsiya / YaIM": "Fixed investment / GDP", "Xorijiy to'g'ridan-to'g'ri investitsiya / YaIM": "Foreign direct investment / GDP",
    "Ta'lim xarajati / YaIM": "Education spending / GDP", "Sog'liqni saqlash xarajati / YaIM": "Health spending / GDP",
    "Umr davomiyligi (yil)": "Life expectancy (years)", "Qashshoqlik ($3.65/kun), aholi ulushi": "Poverty ($3.65/day), share of people",
    "Ijtimoiy himoya qamrovi": "Social protection coverage", "Korrupsiya nazorati (−2.5…+2.5)": "Control of corruption (−2.5…+2.5)",
    "Hukumat samaradorligi (−2.5…+2.5)": "Government effectiveness (−2.5…+2.5)",
    "Qurilish va investitsiya": "Construction and investment", "Ta'lim": "Education", "Tibbiyot": "Health",
    "Ijtimoiy yordam": "Social assistance", "Korrupsiya va jinoyat": "Corruption and crime", "Davlat xaridlari": "Public procurement",
    "Qurilish": "Construction", "Investitsiya": "Investment",
    # what a loan was for
    "COVID-19 va favqulodda holat": "COVID-19 and emergencies", "Byudjetni qo'llab-quvvatlash va islohotlar": "Budget support and reforms",
    "Yo'llar va transport": "Roads and transport", "Suv va irrigatsiya": "Water and irrigation", "Qishloq xo'jaligi": "Agriculture",
    "Ijtimoiy himoya": "Social protection", "Moliya va xususiy sektor": "Finance and private sector",
    "Shahar va mahalla infratuzilmasi": "Urban and local infrastructure", "Raqamli xizmatlar": "Digital services",
    "Ekologiya va iqlim": "Environment and climate", "Boshqa maqsadlar": "Other purposes",
    # sanctions page
    "Sanksiyalar ro'yxati": "Sanctions lists",
    "Bu kompaniya yoki odam xalqaro qora ro'yxatdami? AQSH, BMT, Yevropa Ittifoqi va Buyuk Britaniya ro'yxatlarida bir joyda qidiring.":
        "Is this company or person on an international sanctions list? Search the US, UN, EU and UK lists in one place.",
    "Hamkorlaringiz ko'pmi?": "Many partners to check?",
    "Butun ro'yxatni Excel'dan yuklang — har bir nomni tekshiramiz, har hafta qayta tekshirib, o'zgarsa xabar beramiz, bank uchun hisobot tuzamiz.":
        "Upload the whole list from Excel: we check every name, re-check weekly, tell you when something changes and prepare a report for your bank.",
    "Shaxs yoki kompaniya nomi: masalan Sberbank, Ivanov…": "Name of a person or company, e.g. Sberbank, Ivanov…",
    "— barcha davlatlar —": "— all countries —", "Ro'yxat": "List", "Barcha ro'yxatlar": "All lists", "Qidirish": "Search",
    "Rasmiy ro'yxatlar: AQSH OFAC, BMT Xavfsizlik Kengashi, Yevropa Ittifoqi, Buyuk Britaniya — jami": "Official lists: US OFAC, UN Security Council, European Union, United Kingdom; in total",
    "ta yozuv.": "entries.", "Lotin, kirill va inglizcha yozilishda qidirsa bo'ladi.": "Search in Latin, Cyrillic or English spelling.",
    "Nom mos kelishi — bu shaxs yoki kompaniya ro'yxatda ekanini anglatmaydi: bir xil ismli boshqa odam bo'lishi mumkin. Tug'ilgan sana, manzil, hujjat raqami bilan rasmiy manbada tekshiring":
        "A matching name does not mean this person or company is on the list: someone else may share the name. Check the date of birth, address and document number at the official source",
    "Bu yuridik maslahat emas.": "This is not legal advice.", "Ro'yxatlar hali yuklanmagan": "The lists have not been loaded yet",
    "hozir yuklanmoqda": "loading now", "Ro'yxatlarni yuklash": "Load the lists", "bo'yicha natijalar": "results",
    "Hech narsa topilmadi. Bu “ro'yxatda yo'q” degani emas: nom boshqacha yozilgan bo'lishi mumkin.":
        "Nothing found. That does not mean \"not listed\": the name may be spelled differently.",
    "Nomi": "Name", "Turi": "Type", "Ro'yxat va dastur": "List and programme", "Kiritilgan": "Listed", "Moslik": "Match",
    "boshqa nomlari:": "also known as:",
    "sanksiya ro'yxatlarida shu davlatga bog'langan yozuvlar": "entries on sanctions lists tied to this country",
    "jami yozuv": "entries in total",
    "“Bog'langan” — yozuvdagi manzil, fuqarolik yoki kema bayrog'i shu davlat. Bu davlatning o'zi sanksiya ostida ekanini emas, u yerda ro'yxatdagi shaxs va kompaniyalar qancha ekanini ko'rsatadi.":
        "\"Tied\" means the entry's address, citizenship or ship's flag is this country. It shows how many listed people and companies are there, not whether the country itself is under sanctions.",
    "Sanksiyalar ko'paymoqdami yoki kamaymoqdami?": "Are sanctions rising or falling?", "barcha ro'yxatlar": "all lists",
    "Ko'paymoqda:": "Rising:", "Sekinlashmoqda:": "Slowing:", "O'zgarmagan:": "Flat:", "oxirgi 3 yilda": "the last 3 years brought",
    "ta yangi yozuv, undan oldingi 3 yilda": "new entries; the 3 years before brought",
    "Har yili qancha yangi yozuv kiritildi": "New entries listed each year",
    "BMT, YeI va Buyuk Britaniya kiritilgan sanani beradi; OFAC bermaydi, shuning uchun bu chiziqda OFAC yo'q. Joriy yil hali tugamagan.":
        "The UN, EU and UK publish the date an entry was listed; OFAC does not, so this line leaves OFAC out. The current year is not over yet.",
    "Amaldagi yozuvlar: qo'shilgan va chiqarilganlardan keyin": "Entries in force, after additions and removals",
    "Kuzatuv boshlandi. Chiziq keyingi haftalik yangilanishdan so'ng chiziladi: ro'yxatdan chiqarilganlar ham shu yerda ko'rinadi.":
        "Tracking has started. The line appears after the next weekly update, and it will show removals as well as additions.",
    "Haftalik hisob ro'yxatlar navbatdagi yangilanishida boshlanadi.": "Weekly tracking starts at the next list update.",
    "Kuzatuv boshlangan sana:": "Tracking since:", "Har yangilanishda qo'shilgan va chiqarilganlar": "Added and removed at each update",
    "Sana": "Date", "Qo'shildi": "Added", "Chiqarildi": "Removed", "Farq": "Net",
    "Yangi kiritilganlar": "New entries", "Yil bo'yicha yangi kiritilgan yozuvlar": "New entries listed per year",
    "Amaldagi yozuvlar": "Entries in force", "Amaldagi yozuvlar soni": "Number of entries in force",
    "Asosiy dasturlar": "Main programmes", "Sanksiyalar haqida so'nggi yangiliklar": "Latest sanctions news",
    "birinchi 200": "first 200", "hammasi": "all", "Bu davlatga bog'langan yozuv topilmadi.": "No entries tied to this country.",
    "O'zbekiston eksportyorlari uchun": "For exporters from Uzbekistan",
    "Ro'yxatlarda O'zbekistonga bog'langan yozuvlar:": "Entries on the lists tied to Uzbekistan:", "Hammasini ko'rish →": "See all →",
    "Ikkilamchi sanksiya nima?": "What are secondary sanctions?",
    "AQSH, YeI va Buyuk Britaniya o'z ro'yxatlariga uchinchi davlatlardagi kompaniyalarni ham kiritadi — ko'pincha sanksiya ostidagi davlatga (masalan Rossiya, Eron) ikki tomonlama foydalaniladigan tovar, ehtiyot qism, elektronika yetkazgani yoki cheklovni chetlab o'tishga yordam bergani uchun. Bunday kompaniya bilan ishlagan bank va hamkorlar ham xavfga tushadi: to'lov to'xtatiladi, hisob yopiladi, tovar chegarada ushlanadi.":
        "The US, EU and UK also list companies in third countries, usually for supplying dual-use goods, spare parts or electronics to a sanctioned country (such as Russia or Iran) or for helping it get round restrictions. Banks and partners that deal with such a company are exposed too: payments are frozen, accounts closed and goods held at the border.",
    "Amaliy tekshiruv:": "A practical check:",
    "(1) xaridor, uning egasi va bankini shu yerda va rasmiy manbada qidiring; (2) yakuniy foydalanuvchi va yakuniy manzilni yozma tasdiqlating; (3) tovar ikki tomonlama foydalaniladigan ro'yxatda bormi, aniqlang; (4) shubha bo'lsa — yurist yoki bank komplayens bo'limi bilan maslahatlashing.":
        "(1) search the buyer, its owner and its bank here and at the official source; (2) get the end user and final destination confirmed in writing; (3) find out whether the goods are on a dual-use list; (4) when in doubt, talk to a lawyer or your bank's compliance team.",
    "O'zbekistonga bog'langan yozuvlar": "Entries tied to Uzbekistan", "So'nggi kiritilganlar": "Recently listed",
    "Asosiy savdo hamkorlarida ro'yxatdagi yozuvlar": "Listed entries in main trading partners",
    "Ko'p yozuv — o'sha davlatdagi hamkorni ayniqsa sinchiklab tekshirish kerak degani.": "Many entries means a partner in that country deserves an especially careful check.",
    "Eng ko'p yozuv bog'langan davlatlar": "Countries with the most entries", "Jami": "Total",
    "Ro'yxatlar holati": "List status", "Yozuvlar": "Entries", "Yangilangan": "Updated",
    "Ro'yxatlar haftada bir marta avtomatik yangilanadi.": "The lists update automatically once a week.",
    "Yuklanmoqda…": "Loading…", "Hozir yangilash": "Update now",
    # list names, entry kinds and match labels
    "AQSH (OFAC SDN)": "US (OFAC SDN)", "BMT Xavfsizlik Kengashi": "UN Security Council", "Yevropa Ittifoqi": "European Union",
    "Buyuk Britaniya": "United Kingdom", "Shaxs": "Person", "Tashkilot": "Organisation", "Kema": "Vessel", "Samolyot": "Aircraft",
    "to'liq mos": "exact match", "kuchli o'xshash": "strong match", "qisman o'xshash": "partial match",
    # sanctions programmes
    "Rossiya (Ukrainadagi urush)": "Russia (war in Ukraine)", "Ukraina hududiy yaxlitligiga tahdid": "Threats to Ukraine's territorial integrity",
    "Rossiya: beqarorlashtirish": "Russia: destabilisation", "Rossiya: inson huquqlari": "Russia: human rights", "Belarus": "Belarus",
    "Eron": "Iran", "Iroq": "Iraq", "KXDR (Shimoliy Koreya)": "DPRK (North Korea)", "Suriya": "Syria", "Liviya": "Libya",
    "Terrorizm": "Terrorism", "ISHID / Al-Qoida": "ISIL / Al-Qaida", "Afg'oniston": "Afghanistan", "Venesuela": "Venezuela",
    "Myanma": "Myanmar", "Kiberhujumlar": "Cyber-attacks", "Inson huquqlari": "Human rights", "Kimyoviy qurol": "Chemical weapons",
    "Xalqaro terrorizm": "International terrorism", "Narkotik savdosi": "Drug trafficking", "Eron inqilobiy gvardiyasi": "Iran's Revolutionary Guard",
    "Rossiya (EO 14024)": "Russia (EO 14024)", "Ukraina / Rossiya (EO 13662)": "Ukraine / Russia (EO 13662)", "Kiberjinoyat": "Cybercrime",
    "Korrupsiya va inson huquqlari (Magnitskiy)": "Corruption and human rights (Magnitsky)", "Ommaviy qirg'in quroli": "Weapons of mass destruction",
    "KXDR": "DPRK", "Kuba": "Cuba", "Transmilliy jinoiy guruhlar": "Transnational criminal organisations",
}  # fmt: skip
