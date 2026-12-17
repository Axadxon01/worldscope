# WorldScope Lite

Yengil versiya: bitta Python dasturi, bitta SQLite fayli. Docker, PostgreSQL, Redis kerak emas.
To'liq WorldScope (`frontend/`, `backend/`) o'zgarishsiz qoladi; bu papka undan mustaqil.

## Nima qiladi

- **Yig'adi** (har 30 daqiqada va "Yangilash" tugmasi bilan):
  - **Google News**: istalgan qidiruv va "Dunyo" bosh sahifasi. Kirishni bloklaydigan saytlarning
    sarlavhalari ham shu orqali keladi, masalan `site:reuters.com Uzbekistan`.
  - **GDELT**: butun dunyo matbuoti, 100 dan ortiq tilda.
  - **Telegram**: ochiq kanallar `t.me/s/kanal` veb-ko'rinishi orqali (Kun.uz, Daryo, BBC Русская служба oldindan qo'shilgan).
  - **RSS/Atom**: istalgan lenta.
- **Tahlil qiladi, kalitsiz**: mavzu va davlat teglari (o'zbek, rus, ingliz tillarida), bir xil
  voqea haqidagi xabarlarni guruhlaydi va nechta manba yozganini ko'rsatadi, eng ko'p tilga olingan davlat va mavzular.
- **AI tahlil** (`GEMINI_API_KEY` yoki `ANTHROPIC_API_KEY` bo'lsa): tanlangan davr va mavzu bo'yicha o'zbek, rus yoki
  ingliz tilida brif. Har bir da'vo manbaga `[raqam]` bilan bog'lanadi; fakt, taraf bayonoti va tahlil ajratiladi.

- **Xarita** (`/map`): AI yangiliklardan davlatlar orasidagi muhim bog'liqliklarni topib, dunyo
  xaritasida o'q bilan chizadi. Har bir o'q ustida mohiyatni bir gapda aytadigan bulutcha turadi. Bosilganda
  "tub mantiq" (manfaat, motiv, ehtimoliy oqibat), ishonch darajasi va dalil-manbalar ochiladi. `/map#3`
  havolasi 3-bog'liqlikni to'g'ridan-to'g'ri ochadi. AI bo'lmasa ham, bir xabarda birga tilga olingan
  davlatlar kulrang chiziq bilan ko'rsatiladi. Chegaralar saytning o'zida (Natural Earth), tashqi xizmat
  yoki kalit kerak emas.

- **Ikki davlat** (`/pair`): 196 davlatning (BMT a'zolari, Vatikan, Falastin, Tayvan) istalgan ikkitasini
  ro'yxatdan yoki xaritadan bosib tanlaysiz. Davlatlar uch guruhda: qudratli, o'rta va rivojlanayotgan
  (`pairs.py` dagi `TIER_1`/`TIER_2` ro'yxatlarini o'zgartirish mumkin). Dastur Google News'dan aynan shu
  juftlik haqidagi yangiliklarni qidiradi, AI esa munosabat darajasini (−5…+5), yaxshi va yomon tomonlarni,
  sohalar holatini, kuchlar nisbatini, uchinchi tomonlarni va ehtimolligi ko'rsatilgan 3 ta ssenariyni yozadi.
  Yangilikdan olingan da'volar raqam bilan manbaga bog'lanadi, umumiy bilimdan olinganlari "umumiy" deb belgilanadi.
  Natija saqlanadi; `/pair?a=UZB&b=AUS` havolasi uni qayta ochadi.

- **Raqamlar**: juftlik sahifasida Jahon banki (YaIM, aholi jon boshiga YaIM, aholi, harbiy xarajat, savdo
  ulushi, pul o'tkazmalari) va UN Comtrade (ikki tomonlama tovar eksporti). Kalit kerak emas, 30 kun keshlanadi,
  AI'siz ham ko'rinadi va AI tahliliga ham beriladi.
- **Tarix va bashorat tekshiruvi**: har bir juftlik tahlili saqlanib, ball grafigi chiziladi. Qayta tahlilda
  oldingi ssenariylar beriladi va AI qaysi biri amalga oshayotganini baholaydi.
- **Uchburchak**: ixtiyoriy uchinchi davlat C. Uning A–B munosabatiga ta'siri, A–C va B–C ballari, kim yutadi
  va kimda ta'sir richagi bor.
- **Ko'p tilli guruhlash**: `GEMINI_API_KEY` bo'lsa, sarlavhalarning ma'no vektorlari olinadi va bitta voqea
  haqidagi o'zbekcha, ruscha, inglizcha xabarlar bir guruhga tushadi (bepul limit: daqiqasiga 100 sarlavha).
- **Telegram bot** (`TELEGRAM_BOT_TOKEN`): `/start`, `/bugun`, `/kuzat UZB AUS`, `/kuzatuvlar`, `/bekor`,
  `/juft`, `/qarz`, `/stop`. Har kuni ertalab digest; kuzatilgan juftlik har hafta qayta tahlil qilinadi va ball
  `WS_ALERT_DELTA` (2) ga o'zgarsa ogohlantirish keladi. Webhook o'zi ro'yxatdan o'tadi.

- **Qarzlar** (`/debt?c=UZB`): davlatning tashqi qarzi dinamikasi (jami, davlat qarzi, YaMDga nisbati,
  yillik to'lov, XVF kreditlari), kimga qarzdorligi (davlatlar, ADB, Jahon banki, AIIB, IsDB, EBRD,
  obligatsiyalar), Jahon banki kreditlari ro'yxati va qarzdan keyingi ko'rsatkichlar (investitsiya, ta'lim va
  sog'liqni saqlash xarajati, umr davomiyligi, qashshoqlik, korrupsiya nazorati, hukumat samaradorligi).
  AI tahlili yetti soha bo'yicha nima o'zgarganini yozadi: davlat xaridlari, korrupsiya va jinoyat, qurilish,
  investitsiya, ijtimoiy yordam, ta'lim, tibbiyot. Jinoyat va korrupsiya haqida faqat manbada xabar qilingani
  yoziladi; manbasiz ayblov ko'rsatilmaydi. Juftlik sahifasida esa ikki davlatning bir-biriga qarzi chiqadi.
  Kreditorlar taqsimoti faqat past va o'rta daromadli davlatlar uchun bor (Jahon banki IDS).

- **Sanksiyalar** (`/sanctions`): AQSH OFAC (SDN), BMT Xavfsizlik Kengashi, Yevropa Ittifoqi va Buyuk Britaniya
  rasmiy ro'yxatlari (~33 000 yozuv) bitta jadvalda. Nom bo'yicha qidiruv (lotin, kirill, xatoli yozilish),
  davlat bo'yicha statistika, dasturlar, yillar, sanksiya yangiliklari. O'zbekiston eksportyorlari uchun alohida
  blok: O'zbekistonga bog'langan yozuvlar, asosiy savdo hamkorlarida qancha yozuv borligi va ikkilamchi sanksiya
  haqida tushuntirish. Ro'yxatlar haftada bir yangilanadi; biri yuklanmasa, eskisi qoladi. Nom mosligi —
  yuridik xulosa emas, sahifa buni ochiq yozadi.
- **Xavf indeksi** (`/risk`): 196 davlat uchun 0–100 ball va xarita. Tarkibi: siyosiy barqarorlik (25%),
  boshqaruv sifati (20%), qarz yuki (15%), iqtisodiy holat (15%), sanksiya ro'yxatlaridagi yozuvlar (15%),
  yangiliklarda mojaro ulushi (10%). Manbalar: Jahon banki WDI va WGI, sanksiya ro'yxatlari, saytdagi
  yangiliklar. Har bir raqam yonida uni ballga o'girgan qoida yoziladi; ma'lumot yetarli bo'lmasa ball berilmaydi.
- **OAV talqini** (`/framing`): bitta voqeani turli lagerlar — Rossiya OAV, G'arb, Xitoy davlat OAV,
  O'zbekiston, Markaziy Osiyo, Turkiya, arab dunyosi, Eron, Hindiston, AQSH davlat radiolari, xorijdagi
  mustaqil rus OAV — qanday yoritayotganini solishtiradi: nimani birinchi qo'yadi, nimani aytmaydi, qanday
  baholovchi so'zlar ishlatadi, qaysi faktda hammasi bir xil. Mavzu yozasiz yoki saytning o'zi topgan
  "bir nechta lager yoritgan voqea"ni tanlaysiz. AI faqat sarlavha va qisqa matnni o'qiydi; ikki lagerdan
  kam bo'lsa ishga tushmaydi. Baholovchi so'z faqat sarlavhada haqiqatan bo'lsa ko'rsatiladi.
- **Bot**: `/xavf UZB` — xavf indeksi, `/sanksiya Nom` — ro'yxatlarda qidiruv, `/bogla KOD` — sayt
  akkauntini bog'lash, `/mening` — kuzatuv ro'yxati holati.
- **Akkauntlar**: har kim o'z login va paroli bilan kiradi. Birinchi kirishda `APP_PASSWORD` (sozlash paroli)
  so'raladi va siz o'zingizga login/parol tanlaysiz — siz administrator bo'lasiz, shundan keyin eski umumiy
  parol hech narsani ochmaydi. Administrator "Boshqaruv" sahifasida boshqa odamlarni qo'shadi (vaqtinchalik
  parol bir marta ko'rsatiladi), rejali ishlarni qo'lda ishga tushiradi va zaxira oladi. Parollar
  PBKDF2-SHA256 bilan, sessiyalar faqat xeshi bilan saqlanadi; 10 daqiqada 8 xato urinishdan keyin kirish to'xtaydi.
- **Kuzatuv ro'yxati** (`/watch`): davlatlar va kompaniyalar. Kompaniya sanksiya ro'yxatiga tushsa yoki
  davlatning xavf indeksi 5 balldan ko'p o'zgarsa, ogohlantirish saytda chiqadi va Telegram'ga keladi;
  ertalabki digestda kuzatilayotgan davlatlar haqida alohida qism bo'ladi.
- **Davlat sahifasi** (`/country/UZB`): bitta davlat haqida hammasi — globus, Jahon banki raqamlari, xavf
  indeksi, qarz, sanksiyalar, savdo hamkorlari, AI xaritasidagi aloqalari, juftlik tahlillari, bashoratlar,
  qaysi OAV lagerlari ko'p yozayotgani va so'nggi voqealar.
- **Vaqt mashinasi**: "Globus" sahifasida saqlangan barcha AI xaritalari bo'ylab surgich; har xaritada oldingisiga
  nisbatan yangi va yo'qolgan aloqalar ko'rsatiladi. AI xaritasi har kuni o'zi yaratiladi.
- **Savdo oqimlari**: "Globus" → "Savdo" — tanlangan davlatning eksporti yoki importi hamkorlar bo'yicha (UN
  Comtrade, eng so'nggi hisobot yili), chiziq qalinligi savdo hajmiga mos.
- **Bashoratlar hisobi** (`/predictions`): juftlik tahlilidagi har bir ssenariy ehtimoli va muddati bilan
  yoziladi; muddat o'tgach AI o'sha davr yangiliklari bilan manbali tekshiradi. Sahifada to'g'ri chiqqan ulush,
  Brier bali va ehtimollar kalibrovkasi.
- **PDF**: juftlik, qarz, xavf, davlat, OAV talqini va bashoratlar sahifalarida "📄 PDF" — brauzerning
  "PDF sifatida saqlash" oynasi toza, yorug' ko'rinishda ochiladi.
- **Telefon**: pastki menyu, globus barmoq bilan aylanadi, sahifa esa vertikal suriladi.

- **Uch til** (`/lang/uz`, `/lang/ru`, `/lang/en`): sarlavhadagi 🌐 menyu. Inglizcha jadval `i18n_en.py` da, kalit —
  o'zbekcha matn. Yangiliklar, globus, davlat, qarz va sanksiyalar sahifalari inglizcha to'liq; qolgan chuqur bo'limlarda
  "This section is in Uzbek for now" yozuvi chiqadi (`i18n.UNTRANSLATED`). AI hikoya izohlari ham inglizcha yoziladi.
- **Yangi globus**: multfilm belgilari o'rniga sirtdan ko'tarilgan yorqin yoylar, har yoy tepasida raqam, atmosfera
  nuri, borilgan davlatda puls halqasi. Yozuvlar faqat diqqat markazidagi 3–5 ta aloqada chiqadi.
- **Sanksiyalar trendi**: `/sanctions` va `/sanctions?c=UZB` da ikkita chiziqli grafik — yil bo'yicha yangi kiritilgan
  yozuvlar (BMT, YeI, Buyuk Britaniya sanasi) va amaldagi yozuvlar soni. Har haftalik yangilanishda qo'shilgan va
  chiqarilganlar `sanction_changes`, kunlik jami `sanction_counts` jadvaliga yoziladi, shuning uchun chiziq kamayishni ham
  ko'rsatadi (kuzatuv shu versiyadan boshlanadi; avvalgi chiqarilganlar tiklanmaydi).
- **Qarz qanday o'sdi**: `/debt` da 2008 dan beri tashqi va davlat qarzi grafigi, eng ko'p o'sgan 5 yilga raqamli
  belgi, va har yil uchun hujjatlangan sabablar: qaysi kreditorga qarz ko'paygan (Jahon banki IDS), XVF krediti, o'sha
  yili tasdiqlangan Jahon banki kreditlari va ularning rasmiy maqsadi. AI tahlili katta yillar uchun qisqa izoh yozadi
  va har birini "raqamlardan / yangiliklardan / umumiy bilim" deb belgilaydi.
- Grafiklar serverda oddiy SVG sifatida chiziladi (`charts.py`): skriptsiz ishlaydi va PDF'da ham chiqadi.

Faqat sarlavha, qisqa matn va havola saqlanadi. Paywall va bot himoyasi aylanib o'tilmaydi.
Instagram'ning ochiq API'si yo'q va scraping qoidalariga zid, shuning uchun qo'shilmagan.

## Kompyuterda ishga tushirish

```bash
cd lite
python3 -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export GEMINI_API_KEY=...                           # ixtiyoriy, AI tahlil uchun (bepul tarif bor)
export ANTHROPIC_API_KEY=sk-ant-...                  # ixtiyoriy, Claude bilan tahlil
uvicorn app:app --reload
```

Keyin http://localhost:8000 ni oching. Birinchi yig'ish 1-2 daqiqa oladi.

## Render'ga joylash (bepul)

1. Render → **New → Web Service** → `Axadxon01/worldscope` reposini tanlang.
2. **Root Directory**: `lite`, **Runtime**: Python, **Instance**: Free.
3. **Build Command**: `pip install -r requirements.txt`
4. **Start Command**: `uvicorn app:app --host 0.0.0.0 --port $PORT`
5. **Health Check Path**: `/healthz`
6. Environment: `APP_PASSWORD` (saytga kirish paroli, majburiy tavsiya) va xohlasangiz `GEMINI_API_KEY` va/yoki `ANTHROPIC_API_KEY`.

Doimiy saqlash uchun `DATABASE_URL` qo'shing: Render Postgres (bepul tarifi 30 kunda o'chadi) yoki
Neon (bepul, muddatsiz). Ikkalasida ham "connection string"ni nusxalab, Environment'ga qo'ying.
Neon'da **Connection pooling'ni o'chirib** nusxalang; "-pooler" li manzil berilsa ham dastur o'zi
to'g'ridan-to'g'ri manzilga o'giradi.

### Ma'lumotlar bazasini ko'chirish (masalan, muddati tugayotgan bepul Render bazasidan Neon'ga)

1. Neon'da yangi project oching (WorldScope uchun region: AWS Europe Central 1, Frankfurt) va ulanish
   satrini nusxalang.
2. Render → `worldscope-lite` → Environment → `NEW_DATABASE_URL` = Neon satri. `DATABASE_URL`ga tegmang.
3. Saqlang. Servis qayta ishga tushadi va birinchi marta eski bazadagi hamma jadvalni (akkauntlar,
   kuzatuvlar, tahlillar, yangiliklar, sanksiya ro'yxatlari) Neon'ga bitta tranzaksiyada nusxalaydi.
   Shu vaqtda sahifalar "ko'chirilmoqda" (503) deb javob beradi, `/healthz` esa ishlab turadi.
4. Boshqaruv sahifasidagi "Ma'lumotlar bazasi" qatorida "… eski bazadan ko'chirildi (N yozuv)" chiqadi.
   Keyingi ishga tushishlarda eski bazaga umuman ulanilmaydi, uning muddati tugashi endi ta'sir qilmaydi.

Yangi bazada allaqachon akkaunt yoki yangilik bo'lsa, nusxalash ataylab o'tkazib yuboriladi. Eski baza
bu paytda o'chib bo'lgan bo'lsa, zaxira faylni Boshqaruv → "Zaxirani yuklash" orqali tiklang
(`/admin/export` bilan olingan yoki Telegram'ga har hafta keladigan fayl).

Xavfsizlik: faqat `http(s)` havolalar saqlanadi; o'zgartiruvchi so'rovlar (POST) faqat shu saytning
o'z sahifalaridan qabul qilinadi; Content-Security-Policy va boshqa himoya sarlavhalari yoqilgan.
Bir vaqtda faqat bitta AI ish bajariladi va kunlik limit sarlavhada ko'rinadi.

Bepul tarif cheklovlari: 15 daqiqa ishlatilmasa uxlaydi va ochilganda ~1 daqiqada uyg'onib,
yangiliklarni qayta yig'adi. Disk vaqtinchalik, shuning uchun qayta ishga tushganda saqlangan tahlillar va
qo'shgan manbalaringiz o'chadi. Doimiy manbalarni `sources_default.json` ga yozing.

## Rejali ishlar

Ilova vaqti kelgan ishlarni o'zi bajaradi va qachon bajarganini bazada eslab qoladi: yangiliklar (25 daqiqada),
sanksiya ro'yxatlari (haftada), ertalabki digest (07:00 Toshkentdan keyin), kunlik AI xaritasi, kuzatuv
ro'yxatidagi davlatlarning xavf indeksi, muddati kelgan bashoratlar (kuniga 3 tagacha) va kuzatilgan
juftliklarning haftalik tahlili. Bepul Render xizmati 15 daqiqa so'rovsiz qolsa uxlaydi, shuning uchun
`.github/workflows/lite-cron.yml` uni har 3 soatda va 07:05 da (Toshkent) uyg'otadi va ishlar tugaguncha
uyg'oq ushlab turadi. Buning uchun hech qanday maxfiy token kerak emas. GitHub rejali ishlarni faqat
asosiy (`main`) branch'dan ishga tushiradi. "Boshqaruv" sahifasida har bir ishning oxirgi vaqti va qo'lda
ishga tushirish tugmasi bor.

Ma'lumotlar bazasi: `render-lite.yaml` Blueprint xizmatga `DATABASE_URL` ni umumiy Postgres bazasidan
o'zi beradi (parolni qo'lda ko'chirish kerak emas). Bepul Render bazasining muddati cheklangan: "Boshqaruv"
→ "Zaxirani yuklab olish" bilan akkauntlar, kuzatuvlar, tahlillar va bashoratlarni JSON qilib oling va yangi
bazada "Tiklash" bilan yuklang.

## Sozlamalar

| O'zgaruvchi | Standart | Ma'nosi |
| --- | --- | --- |
| `APP_PASSWORD` | yo'q | Sozlash paroli: birinchi akkaunt (administrator) faqat u bilan yaratiladi. Akkaunt bo'lmasa va bu ham bo'lmasa, sayt ochiq |
| `GEMINI_API_KEY` | yo'q | Gemini bilan AI tahlil (aistudio.google.com/apikey, bepul tarif bor) |
| `ANTHROPIC_API_KEY` | yo'q | Claude bilan AI tahlil |
| `WS_PROVIDER` | `anthropic` | Ikkala kalit bo'lsa, qaysi biri birinchi sinaladi (`gemini` yoki `anthropic`); biri ishlamasa ikkinchisiga o'tadi |
| `WS_GEMINI_MODEL` | avtomatik | Bo'sh bo'lsa eng yangi barqaror Gemini Flash modeli o'zi tanlanadi |
| `WS_MODEL` | `claude-haiku-5-5` | Claude modeli; chuqurroq tahlil uchun `claude-sonnet-5-5` |
| `WS_REFRESH_MIN` | `30` | Necha daqiqada bir yig'ish |
| `WS_KEEP_DAYS` | `7` | Necha kunlik yangilik saqlanadi |
| `WS_DB_PATH` | `lite/data/worldscope.db` | SQLite fayli (`DATABASE_URL` bo'lmasa) |
| `DATABASE_URL` | yo'q | PostgreSQL manzili. Bo'lsa, tahlillar, xaritalar, juftliklar va manbalar qayta ishga tushganda o'chmaydi |
| `WS_DB_SCHEMA` | `lite` | Postgres'dagi sxema; bazani boshqa ilova bilan bo'lishish mumkin, ularning jadvallariga tegilmaydi |
| `WS_AI_DAILY_LIMIT` | `60` | Bir kunda nechta AI ish (tahlil, xarita, juftlik) bajarilishi mumkin |
| `TELEGRAM_BOT_TOKEN` | yo'q | @BotFather bergan token; bot va kunlik digestni yoqadi |
| `PUBLIC_URL` | `https://worldscope-lite.onrender.com` | Bot havolalari va webhook uchun saytning manzili |
| `WS_SANCTIONS_AUTO` | `1` | Ro'yxatlar yo'q yoki 8 kundan eski bo'lsa, ishga tushgach o'zi yuklaydi (~80 MB yuklab olinadi) |
| `CRON_TOKEN` | yo'q | Ixtiyoriy: `/cron/<ish>` va `/cron/jobs` ni tashqaridan chaqirish uchun (GitHub'da `LITE_CRON_TOKEN`); usiz ham ishlar o'zi bajariladi |
| `WS_EMBED_DAILY` | `900` | Kuniga nechta sarlavhaga ma'no vektori olinadi (Gemini bepul tarifi ~1000/kun); kvota tugasa ertasi kungacha kutadi |
| `WS_PRED_PER_DAY` | `3` | Kuniga nechta muddati kelgan bashorat AI bilan tekshiriladi |
| `WS_WATCH_RISK_DELTA` | `5` | Kuzatilayotgan davlatning xavf indeksi necha ballga o'zgarsa ogohlantiriladi |
| `TELEGRAM_BOT_NAME` | avtomatik | Botning @nomi (bo'lmasa ishga tushganda Telegram'dan o'zi oladi) |
| `WS_WEEKLY_PAIRS` | `4` | Haftalik ishda nechta kuzatilgan juftlik qayta tahlil qilinadi |
| `WS_EMBED` | `1` | `0` bo'lsa ma'no vektorlari o'chadi |
| `WS_EMBED_MERGE` | `0.92` | Ma'no o'xshashligi chegarasi |

## Testlar

```bash
cd lite && pip install pytest && python -m pytest -q tests
```

Postgres'da sinash uchun: `TEST_DATABASE_URL=postgresql://... python -m pytest -q tests`.
Testlar internetsiz ishlaydi: har bir manba turi uchun namunaviy javoblar, teglash, guruhlash,
barcha sahifalar, parol va AI brifning havolalari tekshiriladi.
