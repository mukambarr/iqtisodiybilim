<div align="center">

# IqtisodiyBilim

**Iqtisodiyot, moliya va biznes sohasidagi bilimlarni o'zbek tilida keng auditoriyaga yetkazish uchun qurilgan Django asosidagi maqolalar va blog platformasi.**

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Django](https://img.shields.io/badge/Django-6.0-092E20?style=flat-square&logo=django&logoColor=white)](https://djangoproject.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16+-336791?style=flat-square&logo=postgresql&logoColor=white)](https://postgresql.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

</div>

---

## Loyiha haqida

**IqtisodiyBilim** — maqolalar, kategoriyalar/teglar, foydalanuvchi profillari, izoh-reyting tizimi va ikki bosqichli autentifikatsiya (2FA) kabi funksiyalarga ega Django blog platformasi.

---

## Xususiyatlar

- **Maqolalar** — kategoriya va teglar bo'yicha, ko'rishlar soni, o'qish vaqti va nashr sanasi bilan
- **Kategoriya va teglar** — maqolalarni bo'lim va teg bo'yicha filtrlash
- **Izoh va reyting** — maqolalarga 1–5 yulduzli baho va izoh qoldirish
- **Saqlangan maqolalar** — foydalanuvchi o'ziga yoqqan maqolalarni "savatga" saqlashi mumkin
- **Foydalanuvchi tizimi** — email orqali ro'yxatdan o'tish/kirish (`CustomUser`, username emas)
- **Email tasdiqlash** — ro'yxatdan o'tgandan so'ng emailni tasdiqlash, qayta yuborish imkoniyati
- **Ikki bosqichli autentifikatsiya (2FA)** — kirishda email orqali tasdiqlash kodi
- **Parolni tiklash/o'zgartirish** — to'liq parol tiklash oqimi
- **Profil boshqaruvi** — ism, familiya, bio, profil rasmi; emailni o'zgartirish (tasdiqlash orqali)
- **Akkauntni o'chirish** — foydalanuvchi o'z akkauntini o'chira oladi
- **Bog'lanish (Contact)** — ism, email, telegram/instagram, telefon orqali murojaat formasi
- **Maxsus xatolik sahifalari** — masalan, 404

---

## Texnologiyalar

| Texnologiya | Versiya / Kutubxona |
|-------------|---------------------|
| Python | 3.12+ |
| Django | 6.0.1 |
| Ma'lumotlar bazasi | SQLite (dev) / PostgreSQL (prod, `psycopg`) |
| Sozlamalar | `django-environ` |
| Rasm bilan ishlash | `Pillow` |
| Fayl tozalash | `django-cleanup` |
| Prod server | `gunicorn` |

---

## Loyiha tuzilmasi

```
iqtisodiybilim/
├── config/          # Django sozlamalari (settings, urls, wsgi/asgi, errors)
├── apps/
│   ├── user/        # Foydalanuvchi, profil, 2FA, autentifikatsiya
│   ├── article/     # Maqolalar, izohlar, saqlangan maqolalar
│   ├── category/    # Kategoriya va teglar
│   ├── contact/     # Bog'lanish formasi
│   └── common/      # Umumiy yordamchi funksiyalar
├── templates/       # HTML shablonlar (main, pages, emails, registration, two_fa)
├── static/          # CSS, JS, rasmlar
├── requirements/
│   ├── base.txt
│   ├── dev.txt
│   └── prod.txt
├── manage.py
```

---

## O'rnatish

### 1. Reponi clone qilish / papkani ochish

```bash
git clone https://github.com/turdialixasanbayev/iqtisodiybilim.git
cd iqtisodiybilim
```

### 2. Virtual muhit yaratish va faollashtirish

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Kutubxonalarni o'rnatish

Development uchun:

```bash
pip install -r requirements/dev.txt
```

Production uchun:

```bash
pip install -r requirements/prod.txt
```

### 4. Muhit o'zgaruvchilarini sozlash

Loyiha `config/settings.py` faylida `.envs/.env.dev` va `.envs/.env.prod` fayllaridan o'qiydi. `.env.example` namunasiga qarab kerakli faylni to'ldiring:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=http://localhost:8000,http://127.0.0.1:8000
DATABASE_URL=sqlite:///db.sqlite3
EMAIL_HOST_USER=your-email-user
EMAIL_HOST_PASSWORD=your-email-password
DEFAULT_FROM_NAME=IqtisodiyBilim
DEFAULT_FROM_EMAIL=noreply@example.com
```

### 5. Migratsiyalarni bajarish

```bash
python manage.py migrate
```

### 6. Superuser (admin) yaratish

```bash
python manage.py createsuperuser
```

### 7. Static fayllarni yig'ish (production uchun)

```bash
python manage.py collectstatic
```

### 8. Serverni ishga tushirish

```bash
python manage.py runserver
```

Brauzerda oching: [http://127.0.0.1:8000](http://127.0.0.1:8000)
---

## Asosiy URL manzillar

| Bo'lim | Manzil |
|--------|--------|
| Bosh sahifa | `/` |
| Maqolalar ro'yxati | `/articles/` |
| Maqola tafsiloti | `/article-detail/<slug>/` |
| Kategoriya | `/categories/<slug>/` |
| Saqlangan maqolalar | `/saved-articles/` |
| Ro'yxatdan o'tish | `/register/` |
| Kirish | `/login/` |
| Profil | `/my-profile/` |
| Bog'lanish | `/contact/` |

---

## Hissa qo'shish

1. Fork qiling
2. Yangi branch yarating: `git checkout -b feature/yangi-xususiyat`
3. O'zgarishlarni commit qiling: `git commit -m "feat: yangi xususiyat qo'shildi"`
4. Push qiling: `git push origin feature/yangi-xususiyat`
5. Pull Request yuboring

---

## Litsenziya

Bu loyiha [MIT](LICENSE) litsenziyasi ostida tarqatiladi.
