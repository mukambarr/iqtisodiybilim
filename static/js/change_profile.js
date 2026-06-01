document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('profileForm');

    // Django avtomatik generatsiya qiladigan IDlar (Hujjat yuklangach aniqlanadi)
    const firstNameInput = document.querySelector('input[name="first_name"]');
    const lastNameInput = document.querySelector('input[name="last_name"]');
    const bioInput = document.querySelector('textarea[name="bio"]');
    const fileInput = document.querySelector('input[type="file"]');
    const avatarPreview = document.getElementById('avatarPreview');
    const cancelBtn = document.getElementById('btnCancel');

    // Form elementlariga tezkor kirish uchun ob'ekt (ID dinamik bo'lsa ham ishlaydi)
    const fields = [
        { el: firstNameInput, key: 'profile_first_name' },
        { el: lastNameInput, key: 'profile_last_name' },
        { el: bioInput, key: 'profile_bio' }
    ];

    // ==========================================
    // 1. RASM PREVIEW (YUKLANGANDA AKSDETTIRISH)
    // ==========================================
    if (fileInput && avatarPreview) {
        // CSS dagi yo'qotish klassini dinamik qo'shib qo'yamiz (Chunklik ko'rinmasligi uchun)
        fileInput.classList.add('avatar-file-input');

        fileInput.addEventListener('change', function () {
            if (this.files && this.files[0]) {
                const reader = new FileReader();
                reader.onload = e => {
                    avatarPreview.src = e.target.result;
                };
                reader.readAsDataURL(this.files[0]);
            }
        });
    }

    // ==========================================
    // 2. LOCALSTORAGE (Ctrl+R dan himoya)
    // ==========================================

    // Sahifa yuklanganda xotiradan ma'lumotlarni tiklash
    fields.forEach(field => {
        if (!field.el) return;
        const savedValue = localStorage.getItem(field.key);
        if (savedValue !== null) {
            field.el.value = savedValue;
        }
    });

    // Foydalanuvchi yozayotgan har bir lahzada xotiraga saqlash
    fields.forEach(field => {
        if (!field.el) return;
        field.el.addEventListener('input', () => {
            localStorage.setItem(field.key, field.el.value);
        });
    });

    // O'chirish funksiyasi (Kodni takrorlamaslik uchun)
    function clearProfileStorage() {
        fields.forEach(field => {
            localStorage.removeItem(field.key);
        });
    }

    // Forma muvaffaqiyatli saqlanganda xotirani tozalash
    if (form) {
        form.addEventListener('submit', clearProfileStorage);
    }

    // Foydalanuvchi "Bekor qilish" tugmasini bossa ham xotira tozalanadi
    if (cancelBtn) {
        cancelBtn.addEventListener('click', clearProfileStorage);
    }
});
