<div align="center">

# 💰 iqtisodiybilim.uz

### O'zbek tilida iqtisodiy savodxonlikni oshiruvchi ta'lim platformasi

<p>
<img src="https://img.shields.io/badge/Django-6.0.7-092E20?style=flat-square&logo=django&logoColor=white"/>
<img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/PostgreSQL-psycopg%203-4169E1?style=flat-square&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/Gunicorn-production-499848?style=flat-square&logo=gunicorn&logoColor=white"/>
<img src="https://img.shields.io/badge/License-MIT-FFD23F?style=flat-square"/>
</p>

<p><i>Sof HTML • CSS • JavaScript bilan qo'lda ishlangan, freymvorksiz "dark glassmorphism" dizayn</i></p>

</div>

<br/>

## 📚 Mundarija

- [Loyiha haqida](#-loyiha-haqida)
- [Asosiy imkoniyatlar](#-asosiy-imkoniyatlar)
- [Texnologiyalar to'plami](#️-texnologiyalar-toplami)
- [Loyiha strukturasi](#️-loyiha-strukturasi)
- [Django ilovalari](#-django-ilovalari-chuqur-tahlil)
- [Ma'lumotlar bazasi sxemasi](#-malumotlar-bazasi-sxemasi)
- [URL xaritasi](#-url-xaritasi)
- [Admin panel](#-admin-panel)
- [Dizayn tizimi](#-dizayn-tizimi)
- [Sahifalar ro'yxati](#-sahifalar-royxati)
- [O'rnatish](#-ornatish-lokal-muhitda)
- [Production'ga chiqarish](#-productionga-chiqarish)
- [Litsenziya](#-litsenziya)

---

## 📖 Loyiha haqida

**iqtisodiybilim.uz** — iqtisodiy maqolalar, tahlillar, tadbirlar va kundalik moliyaviy savodxonlik vositalarini birlashtirgan, **Django** asosida qurilgan o‘zbekcha ta’lim platformasi.

Loyiha **toza arxitektura (clean architecture)** tamoyillariga amal qiladi: har bir funksional blok (foydalanuvchilar, maqolalar, kategoriyalar, aloqa) alohida Django ilovasi (app) sifatida ajratilgan, har bir ilova esa o'z ichida `models/`, `views/`, `forms/`, `admin/`, `urls/` kabi papkalarga bo'lingan — bitta katta `models.py` yoki `views.py` fayli o'rniga mantiqiy jihatdan alohida fayllar ishlatiladi. Bu loyihani kengaytirish va qo'llab-quvvatlashni sezilarli osonlashtiradi.

> 🎨 **Dizayn falsafasi:** Frontend hech qanday CSS/JS freymvorksiz (Bootstrap yo'q, Tailwind yo'q) — barcha vizual tizim `base.html` ichida qo'lda yozilgan, zamonaviy neon-aksentli "dark glassmorphism" uslubida.

---

## ✨ Asosiy imkoniyatlar

<table>
<tr>
<td width="50%" valign="top">

**👤 Foydalanuvchilar tizimi**
- Email orqali ro'yxatdan o'tish va kirish (username yo'q)
- Shaxsiy kabinet, profil tahrirlash, avatar yuklash
- Hisobni butunlay o'chirish imkoniyati
- Django admin uchun maxsus foydalanuvchi va ruxsat tizimi

**📰 Maqolalar tizimi**
- Kategoriya va teglar bo'yicha filtrlash
- 1–5 yulduzli reyting va izohlar tizimi
- O'qish vaqti (reading time) avtomatik hisoblanadi
- Ko'rishlar soni (views) hisoblagichi
- O'xshash maqolalar (related articles) tavsiyasi

</td>
<td width="50%" valign="top">

**💾 Saqlangan maqolalar**
- Har bir foydalanuvchi uchun shaxsiy "keyinroq o'qish" ro'yxati
- Bir bosishda saqlash/o'chirish (toggle)

**📅 Tadbirlar**
- Tadbirlar ro'yxati va batafsil sahifasi

**📩 Aloqa**
- Admin panelga to'g'ridan-to'g'ri tushuvchi murojaat formasi

**⚙️ Texnik jihatlar**
- Domenga qarab avtomatik marshrutlash (`admin.iqtisodiybilim.uz`)
- Alohida `static.` va `media.` subdomenlari orqali fayl xizmati
- Media fayllarni avtomatik tozalovchi `django-cleanup`

</td>
</tr>
</table>

### Amaliy moliyaviy savodxonlik
- Jamg‘arma o‘sishi va maqsadiga yetish muddatini hisoblash
- Annuitet kredit to‘lovi, qarz yuki, inflyatsiya va oilaviy budjet kalkulyatorlari
- Iqtisodiyot, moliya, biznes va raqamli xavfsizlik bo‘yicha izohli mini-testlar
- Qidiriladigan iqtisodiy lug‘at hamda Markaziy bankdan olinadigan valyuta kurslari
- Budjet, jamg‘arma, kredit va firibgarlikdan himoyalanish bo‘yicha amaliy yo‘l-yo‘riq
- Interfeys uchun o‘zbek lotin, diakritikali o‘zbek yozuvi (Ö/Ğ/Ş), ingliz va rus tillari tanlovi
- Light/Dark rejim — tanlov brauzerda saqlanadi va dastlab qurilma mavzusiga moslashadi
- `/sitemap.xml` orqali qidiruv tizimlariga ochiq sahifalarni taqdim etish

Til tanlovi hozir interfeys matnlarini va o‘zbekcha muqobil yozuvni almashtiradi. Maqola, tadbir va ayrim o‘quv matnlari alohida tarjima qilinmaguncha o‘zbekcha ko‘rinishi mumkin.

---

## 🛠️ Texnologiyalar to'plami

| Kategoriya | Texnologiya |
|---|---|
| **Backend freymvork** | Django `6.0.7` |
| **Dasturlash tili** | Python `3.12+` |
| **Ma'lumotlar bazasi** | PostgreSQL (`psycopg` `3.3.4` drayveri orqali) |
| **Muhit sozlamalari** | `django-environ` `0.14.0` (`.env` fayl orqali) |
| **Rasm boshqaruvi** | `Pillow` `12.3.0`, `django-cleanup` `9.0.0` |
| **Production server** | `gunicorn` `26.0.0` |
| **Frontend** | Sof HTML5 / CSS3 / Vanilla JavaScript (freymvorksiz) |
| **Shriftlar** | Unbounded, Space Grotesk, Inter, JetBrains Mono (Google Fonts) |

<sub>To'liq ro'yxat — <code>requirements.txt</code> faylida.</sub>

---

## 🗂️ Loyiha strukturasi

```
iqtisodiybilim/
├── manage.py                     # Django boshqaruv skripti
├── requirements.txt               # Python kutubxonalari ro'yxati
├── .env.example                   # Muhit o'zgaruvchilari namunasi
├── LICENSE                        # MIT litsenziyasi
│
├── apps/                          # Barcha Django ilovalari
│   │
│   ├── user/                      # 👤 Foydalanuvchi, profil, autentifikatsiya
│   │   ├── models/                #     CustomUser, Profile
│   │   ├── managers/              #     CustomUserManager (email-asosidagi)
│   │   ├── signals/               #     post_save → avtomatik Profile yaratish
│   │   ├── forms/                 #     Register / Login / ChangeProfile
│   │   ├── admin/                 #     CustomUserAdmin, ProfileAdmin (rasm preview bilan)
│   │   ├── views/                 #     Login, Register, Logout, Profil, Sozlamalar
│   │   └── urls/                  #     auth.py, changes.py, others.py
│   │
│   ├── article/                   # 📰 Maqolalar, tadbirlar, izohlar
│   │   ├── models/                #     Article, Comment, Event, SavedBasket(+Item)
│   │   ├── forms/                 #     CommentForm (reyting + matn)
│   │   ├── admin/                 #     Article/Comment/Event/SavedBasket adminlari
│   │   ├── views/                 #     articles.py, events.py, others.py, saved_articles.py
│   │   └── urls/                  #     4 ta alohida url modul
│   │
│   ├── category/                  # 🏷️ Kategoriya va teglar
│   │   ├── models/                #     Category, Tag
│   │   ├── admin/                 #     CategoryAdmin, TagAdmin
│   │   └── views/, urls/
│   │
│   └── contact/                   # 📩 "Biz bilan bog'laning"
│       ├── models/                #     Contact
│       ├── forms/                 #     ContactForm
│       ├── admin/                 #     ContactAdmin
│       └── views/, urls/
│
├── config/                        # Loyihaning markaziy "yurak" qismi
│   ├── settings.py                #     Django sozlamalari (.env orqali o'qiladi)
│   ├── urls.py                    #     Asosiy sayt marshrutlari
│   ├── admin_urls.py              #     admin.iqtisodiybilim.uz uchun alohida marshrut
│   ├── custom_middlewares.py      #     HostBasedRoutingMiddleware
│   ├── global_context.py          #     Har bir sahifada categories/tags mavjud qiladi
│   └── errors.py                  #     Maxsus 404 xato sahifasi handleri
│
├── templates/                     # Barcha HTML shablonlar (Django Template Language)
│   ├── base.html                  #     Umumiy layout — header, footer, to'liq dizayn tizimi
│   ├── home.html, about.html, articles.html, article_detail.html
│   ├── categories.html, events.html, event_detail.html
│   ├── contact.html, login.html, register.html
│   ├── my_profile.html, change_profile.html, saved_articles.html
│   └── 404.html
│
└── static/                        # Statik fayllar (favicon, default rasm va h.k.)
```

---

## 🧩 Django ilovalari — chuqur tahlil

### 👤 `apps/user`

Loyihaning autentifikatsiya yadrosi. Standart Django `username`dan butunlay voz kechilgan — foydalanuvchilar faqat **email + parol** bilan tizimga kiradi.

- **`CustomUser`** — `AbstractUser`dan meros, `username`, `first_name`, `last_name` maydonlari olib tashlangan, `email` yagona (`unique=True`) identifikator
- **`CustomUserManager`** — `create_user` / `create_superuser` metodlarida qat'iy validatsiya (masalan, oddiy userga `is_staff=True` berilsa xatolik chiqaradi)
- **`Profile`** — `CustomUser` bilan `OneToOne` bog'langan, `post_save` signali orqali **har bir yangi foydalanuvchi ro'yxatdan o'tishi bilan avtomatik yaratiladi**
- **`RegisterForm`** — email va parol validatsiyasi (parol kamida 6 belgi, email takrorlanmasligi tekshiriladi)
- **`LoginForm`** — `authenticate()` orqali email/parol tekshiradi, xato bo'lsa "Email yoki parol noto'g'ri" xabari
- **Admin panelda**: `CustomGroupAdmin`, `CustomUserAdmin` (fieldsets bilan chiroyli tashkil etilgan), `ProfileAdmin` (rasm oldindan ko'rish — `image_preview` va qisqartirilgan bio bilan)

### 📰 `apps/article`

Platformaning kontent yadrosi.

- **`Article`** — sarlavha, rasm, tavsif, muallif, kategoriya, teglar (ko'p-ko'p bog'lanish), ko'rishlar soni; `average_rate`, `rate_count`, `comment_count` — property'lar orqali izohlardan real vaqtda hisoblanadi
- **`Comment`** — 1 dan 5 gacha yulduzcha (`RATE_CHOICES`) + matnli izoh; foydalanuvchi o'chirilsa izoh `SET_NULL` bilan saqlanib qoladi ("Deleted User" sifatida ko'rsatiladi)
- **`Event`** — tadbirlar uchun alohida model, `slug` orqali SEO-friendly URL
- **`SavedBasket` / `SavedBasketItem`** — har foydalanuvchi uchun bitta "savat", ichida saqlangan maqolalar; bir maqola bir marta saqlanishi `UniqueConstraint` bilan ta'minlangan
- **Admin panelda**: `ArticleAdmin`da `slug` sarlavhadan avtomatik to'ldiriladi (`prepopulated_fields`), muallif/kategoriya bo'yicha `autocomplete_fields` — katta ma'lumotlar bazasida tezkor qidiruv uchun

### 🏷️ `apps/category`

Eng sodda, lekin markazlashgan ilova — `Category` va `Tag` modellari orqali maqolalarni tasniflaydi. `global_context.py` orqali bu ikkalasi **har bir sahifada** (headerda, sidebar'da, footer'da) avtomatik mavjud bo'ladi — har bir view'da alohida so'rov yozish shart emas.

### 📩 `apps/contact`

Oddiy, ammo puxta ishlangan aloqa formasi — foydalanuvchi xabari to'g'ridan-to'g'ri `Contact` modeli sifatida saqlanadi va admin panelda ko'rinadi. Har bir maydon uchun o'zbekcha xato xabarlari (`error_messages`) belgilangan.

---

## 🗃️ Ma'lumotlar bazasi sxemasi

```
CustomUser ──1:1── Profile
    │
    ├──1:N── Article ──N:1── Category
    │            │ │
    │            │ └──N:M── Tag
    │            │
    │            └──1:N── Comment ──N:1── CustomUser
    │
    ├──1:1── SavedBasket ──1:N── SavedBasketItem ──N:1── Article
    │
    └──1:N── Comment

Event  (mustaqil model — Category/Tag bilan bog'lanmagan)
Contact  (mustaqil model — faqat admin uchun)
```

---

## 🧭 URL xaritasi

| Yo'nalish | URL manzili | Nomi (`name`) |
|---|---|---|
| Bosh sahifa | `/` | `home` |
| Haqimizda | `/about/` | `about` |
| Maqolalar ro'yxati | `/articles/` | `articles` |
| Maqola batafsil | `/articles/<slug>/` | `article_detail` |
| Maqolani saqlash/olib tashlash | `/articles/<id>/toggle-save/` | `toggle_save_article` |
| Izohni o'chirish | `/comments/<id>/delete/` | `delete_comment` |
| Kategoriya bo'yicha | `/articles/categories/<slug>/` | `categories` |
| Tadbirlar | `/events/` | `events` |
| Amaliy vositalar | `/tools/` | `tools_home` |
| Kalkulyatorlar | `/calculators/` | `calculators` |
| O‘rganish yo‘li | `/learning/` | `learning` |
| Mini-testlar | `/quiz/` | `quiz` |
| Iqtisodiy lug‘at | `/glossary/` | `glossary` |
| Rasmiy ko‘rsatkichlar | `/indicators/` | `indicators` |
| XML sitemap | `/sitemap.xml` | `django.contrib.sitemaps.views.sitemap` |
| Tadbir batafsil | `/events/event-detail/<slug>/` | `event_detail` |
| Aloqa | `/contact/` | `contact` |
| Ro'yxatdan o'tish | `/auth/register/` | `register` |
| Kirish | `/auth/login/` | `login` |
| Chiqish | `/auth/logout/` | `logout` |
| Profilim | `/profile/` | `my_profile` |
| Saqlangan maqolalar | `/profile/saved-articles/` | `saved_articles` |
| Profilni tahrirlash | `/profile/edit/` | `edit_profile` |
| Hisobni o'chirish | `/profile/settings/delete/` | `delete_account` |

> 🌐 `admin.iqtisodiybilim.uz` subdomeni `HostBasedRoutingMiddleware` orqali butunlay alohida `config/admin_urls.py`ga yo'naltiriladi — asosiy sayt marshrutlaridan mustaqil.

---

## 🛡️ Admin panel

Django admin `apps/user/admin/base.py` orqali to'liq brendlashtirilgan:

- **Sarlavha:** "iqtisodiybilim.uz Admin Paneli"
- **Bo'sh qiymatlar:** standart `-` o'rniga o'zbekcha "Mavjud emas" ko'rsatiladi
- Har bir model uchun qidiruv (`search_fields`), filtr (`list_filter`) va tezkor tanlov (`autocomplete_fields`) sozlangan
- `ProfileAdmin`da foydalanuvchi rasmi to'g'ridan-to'g'ri jadvalda dumaloq preview sifatida ko'rinadi

---

## 🎨 Dizayn tizimi

Frontend `base.html` ichida markazlashtirilgan yagona dizayn tizimiga asoslanadi — hech qanday tashqi CSS freymvork ishlatilmagan.

### 🎨 Ranglar palitrasi

| Rang | Kod | Vazifasi |
|---|---|---|
| ⬛ Fon | `#05060A` | Asosiy qorong'i fon |
| 🟢 Yashil | `#00FFA3` | Asosiy aksent — tugmalar, urg'u, linklar |
| 🟣 Magenta | `#FF2E9F` | Ikkinchi aksent rang |
| 🔵 Siyan | `#00E5FF` | Uchinchi aksent rang |
| 🟡 Amber | `#FFD23F` | To'rtinchi aksent rang |
| ⬜ Matn | `#F7F8FC` | Asosiy matn rangi |

### 🔤 Shriftlar (Google Fonts)

| Shrift | Vazifasi |
|---|---|
| **Unbounded** (500–900) | Katta sarlavhalar — qalin, zamonaviy geometrik uslub |
| **Space Grotesk** (500–700) | Karta sarlavhalari |
| **Inter** (400–600) | Asosiy o'qiladigan matn |
| **JetBrains Mono** (500–700) | Badge, label, "eyebrow" yozuvlari |

### ✨ Vizual effektlar

- 🌌 Canvas API asosida animatsiyali particle-tarmoq fon
- 🖱️ Maxsus kursor — nuqta + halqa (faqat sichqonchali qurilmalarda, `pointer: fine`)
- 🌈 Aurora uslubidagi sekin harakatlanuvchi blob fon animatsiyasi
- ✨ SVG shovqin (noise) tekstura qatlami — organik "film grain" hissi beradi
- 🪟 Glassmorphism uslubidagi shaffof, xiralashgan (blur) kartalar

### 🧱 Qayta ishlatiluvchi komponentlar

`base.html`da e'lon qilingan va **barcha** sahifalarda ishlatiladigan umumiy klasslar:

```css
.container          /* markazlashgan kontent kengligi — 1180px */
.section             /* bo'lim padding'i — 84px 0 */
.eyebrow             /* rangli pill-badge (--green/--magenta/--cyan) */
.grid--2/3/4         /* responsive tarmoq (980px→2, 640px→1 ustun) */
.card                /* umumiy glass karta bazasi + hover/glow modifikatorlari */
.icon-badge          /* 44×44 rangli ikonka konteyneri */
.stat-number         /* gradient rangli katta raqamlar */
.breadcrumb           /* "Uy / ... / joriy sahifa" navigatsiyasi */
.page-hero            /* ichki sahifalar uchun umumiy hero qolipi */
.alert                /* Django messages — 5 soniyadan keyin avtomatik yo'qoladi */
```

---

## 📄 Sahifalar ro'yxati

| # | Sahifa | Fayl | Qisqacha tavsif |
|---|---|---|---|
| 1 | 🏠 Bosh sahifa | `home.html` | Hero blok, so'nggi/ommabop maqolalar, tadbirlar, kategoriyalar |
| 2 | ℹ️ Haqimizda | `about.html` | Loyiha tarixi, vazifasi, ish tamoyillari |
| 3 | 📚 Maqolalar | `articles.html` | Barcha maqolalar ro'yxati |
| 4 | 📰 Maqola batafsil | `article_detail.html` | To'liq matn, reyting, izohlar, o'xshash maqolalar |
| 5 | 🏷️ Kategoriya | `categories.html` | Tanlangan kategoriya bo'yicha filtrlangan maqolalar |
| 6 | 📅 Tadbirlar | `events.html` | Barcha tadbirlar ro'yxati |
| 7 | 📅 Tadbir batafsil | `event_detail.html` | Tadbir haqida to'liq ma'lumot |
| 8 | 📩 Aloqa | `contact.html` | Bog'lanish formasi |
| 9 | 🔐 Kirish | `login.html` | Email/parol orqali tizimga kirish |
| 10 | 📝 Ro'yxatdan o'tish | `register.html` | Yangi hisob yaratish |
| 11 | 👤 Profilim | `my_profile.html` | Shaxsiy ma'lumotlar va statistika |
| 12 | ✏️ Profilni tahrirlash | `change_profile.html` | Ism, familiya, bio, avatar o'zgartirish |
| 13 | 💾 Saqlanganlar | `saved_articles.html` | Foydalanuvchi saqlagan maqolalar ro'yxati |
| 14 | 🚫 404 | `404.html` | Maxsus dizaynli xatolik sahifasi |

---

## ⚙️ O'rnatish (lokal muhitda)

### 1️⃣ Repozitoriyani klonlash

```bash
git clone https://github.com/mukambarr/iqtisodiybilim.git
cd iqtisodiybilim
```

### 2️⃣ Virtual muhit yaratish va faollashtirish

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3️⃣ Kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4️⃣ Muhit o'zgaruvchilarini sozlash

`.env.example` faylidan nusxa olib, `.env` faylini yarating:

```bash
cp .env.example .env
```

`.env` faylini quyidagicha to'ldiring:

```env
SECRET_KEY=django-insecure-your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgres://user:password@localhost:5432/iqtisodiybilim
CSRF_TRUSTED_ORIGINS=http://localhost:8000
```

### 5️⃣ Ma'lumotlar bazasini tayyorlash

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6️⃣ Serverni ishga tushirish

```bash
python manage.py runserver
```

Sayt manzili: **http://127.0.0.1:8000/** &nbsp;•&nbsp; Admin panel: **http://127.0.0.1:8000/admin/**

---

## 🚀 Production'ga chiqarish

Loyiha production-ready holatda — quyidagi jihatlar allaqachon sozlangan:

- ✅ `gunicorn` orqali WSGI serverni ishga tushirish (`gunicorn config.wsgi:application`)
- ✅ `DEBUG=False` bo'lganda avtomatik yoqiladigan xavfsizlik sozlamalari: `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`
- ✅ Statik va media fayllar alohida subdomenlarda xizmat ko'rsatishga tayyor (`static.iqtisodiybilim.uz`, `media.iqtisodiybilim.uz`)
- ✅ `HostBasedRoutingMiddleware` orqali admin panel alohida subdomenga (`admin.iqtisodiybilim.uz`) ajratilgan

```bash
python manage.py collectstatic --noinput
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

---

## 📜 Litsenziya

Ushbu loyiha **MIT litsenziyasi** asosida tarqatiladi.

<div align="center">

---

**Muallif e'tibori uchun:** ushbu README loyiha manba kodi asosida avtomatik tuzilgan hujjatdir.

Made with 💚 for **iqtisodiybilim.uz**

</div>
