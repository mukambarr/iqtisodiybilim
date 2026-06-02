<div align="center">

# IqtisodiyBilim

**Iqtisodiyot sohasidagi bilimlarni keng auditoriyaga yetkazish maqsadida yaratilgan maqolalar va blog platforma veb-sayti.**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=flat-square&logo=django&logoColor=white)](https://djangoproject.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16+-336791?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.x-7952B3?style=flat-square&logo=bootstrap&logoColor=white)](https://getbootstrap.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

**[🌐 iqtisodiybilim.uz](https://iqtisodiybilim.uz)** — Live demo

</div>

---

## Loyiha haqida

**IqtisodiyBilim** — iqtisodiyot, moliya va biznes sohasidagi bilimlarni o'zbek tilida keng auditoriyaga yetkazish uchun qurilgan Django asosidagi blog va maqolalar platformasi.

---

## Xususiyatlar

- **Maqolalar boshqaruvi** — yaratish, tahrirlash va o'chirish
- **Kategoriyalar** — bo'limlar bo'yicha filtrlash va navigatsiya
- **Qidiruv** — maqolalar bo'yicha to'liq matnli qidiruv
- **Autentifikatsiya** — ro'yxatdan o'tish va kirish tizimi
- **Rasm yuklash** — maqolalarga media fayl biriktirish
- **Responsiv dizayn** — barcha qurilmalar uchun moslashgan
- **Admin panel** — kontent va foydalanuvchilarni boshqarish

---

## Texnologiyalar

| Texnologiya | Versiya |
|-------------|---------|
| Python | 3.12+ |
| Django | 5.x+ |
| PostgreSQL | 16+ |
| Bootstrap | 5.x |
| HTML / CSS | — |

---

## O'rnatish

### 1. Reponi clone qilish

```bash
git clone https://github.com/turdialixasanbayev/iqtisodiybilim.git
cd iqtisodiybilim
```

### 2. Virtual muhit yaratish va faollashtirish

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Kutubxonalarni o'rnatish

```bash
pip install -r requirements/dev.txt
```

### 4. `.env` faylini sozlash

`.env.example` faylini nusxalab, `.env` nomi bilan saqlang:

```bash
cp .env.example .env
```

Keyin qiymatlarni to'ldiring:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgres://user:password@localhost:5432/iqtisodiybilim
```

### 5. Migratsiyalarni bajarish

```bash
python manage.py migrate
```

### 6. Superuser yaratish

```bash
python manage.py createsuperuser
```

### 7. Serverni ishga tushirish

```bash
python manage.py runserver
```

Brauzerda oching: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## Loyiha tuzilmasi

```
iqtisodiybilim/
├── config/               # Django sozlamalari (settings, urls, wsgi)
├── articles/             # Maqolalar ilovasi
├── users/                # Foydalanuvchilar ilovasi
├── templates/            # HTML shablonlar
├── static/               # CSS, JS, rasmlar
├── media/                # Yuklangan fayllar
├── requirements/
│   └── dev.txt
├── manage.py
└── .env.example
```

---

## Testlarni ishga tushirish

```bash
python manage.py test
```

---

## Hissa qo'shish

Pull request va issue'lar qabul qilinadi. Katta o'zgartirishlar uchun avval `issue` oching.

1. Fork qiling
2. Yangi branch yarating: `git checkout -b feature/yangi-xususiyat`
3. O'zgarishlarni commit qiling: `git commit -m "feat: yangi xususiyat qo'shildi"`
4. Push qiling: `git push origin feature/yangi-xususiyat`
5. Pull Request yuboring

---

## Litsenziya

Bu loyiha [MIT](LICENSE) litsenziyasi ostida tarqatiladi.

---

<div align="center">

**Turdiali Xasanbayev**

[GitHub](https://github.com/turdialixasanbayev) · [xasanbayev.uz](https://xasanbayev.uz)

</div>
