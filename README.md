# 📰 IqtisodiyBilim

**IqtisodiyBilim** — iqtisodiyot sohasidagi bilimlarni keng auditoriyaga yetkazish maqsadida yaratilgan maqolalar va blog platforma veb-sayti. Django asosida qurilgan.

---

## 🌐 Demo

> [iqtisodiybilim.uz](https://iqtisodiybilim.uz) *(mavjud bo'lsa)*

---

## 🚀 Xususiyatlar

- 📝 Maqolalar yaratish, tahrirlash va o'chirish
- 🗂️ Kategoriyalar bo'yicha filtrlash
- 🔍 Maqolalar bo'yicha qidiruv
- 👤 Foydalanuvchi autentifikatsiyasi (ro'yxatdan o'tish / kirish)
- 🖼️ Rasm yuklash imkoniyati
- 📱 Responsiv dizayn
- 🔒 Admin panel orqali boshqaruv

---

## 🛠️ Texnologiyalar

| Texnologiya     | Versiya  |
|-----------------|----------|
| Python          | 3.10+    |
| Django          | 4.x+     |
| PostgreSQL      | 14+      |
| HTML/CSS        | —        |
| Bootstrap       | 5.x      |

---

## ⚙️ O'rnatish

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
pip install -r requirements.txt
```

### 4. `.env` faylini sozlash

`.env.example` faylini nusxalab, `.env` nomi bilan saqlang va qiymatlarni to'ldiring:

```bash
cp .env.example .env
```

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

## 📁 Loyiha tuzilmasi

```
iqtisodiybilim/
├── config/               # Django sozlamalari (settings, urls, wsgi)
├── articles/             # Maqolalar ilovasi
├── users/                # Foydalanuvchilar ilovasi
├── templates/            # HTML shablonlar
├── static/               # CSS, JS, rasmlar
├── media/                # Yuklangan fayllar
├── requirements.txt
├── manage.py
└── .env.example
```

---

## 🧪 Testlarni ishga tushirish

```bash
python manage.py test
```

---

## 🤝 Hissa qo'shish

Pull request va issues qabul qilinadi. Katta o'zgartirishlar uchun avval `issue` oching.

1. Fork qiling
2. Yangi branch yarating: `git checkout -b feature/yangi-xususiyat`
3. O'zgarishlarni commit qiling: `git commit -m "feat: yangi xususiyat qo'shildi"`
4. Push qiling: `git push origin feature/yangi-xususiyat`
5. Pull Request yuboring

---

## 📄 Litsenziya

Bu loyiha [MIT](LICENSE) litsenziyasi ostida tarqatiladi.

---

## 👨‍💻 Muallif

**Turdiali Xasanbayev**
- GitHub: [@turdialixasanbayev](https://github.com/turdialixasanbayev)
- Veb-sayt: [xasanbayev.uz](https://xasanbayev.uz)
