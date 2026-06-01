document.addEventListener('DOMContentLoaded', () => {

    // ==========================================
    // 1. PAROL KO'RSATISH/YASHIRISH SKRIPTI
    // ==========================================
    document.querySelectorAll('.toggle-password').forEach(btn => {
        btn.addEventListener('click', () => {
            const inputId = btn.getAttribute('data-target-id');
            const input = document.getElementById(inputId);

            if (!input) return;

            const isPassword = input.type === 'password';
            input.type = isPassword ? 'text' : 'password';
            btn.textContent = isPassword ? '🙈' : '👁';
        });
    });

    // ==========================================
    // 2. LOCALSTORAGE GA SAQLASH SKRIPTI (Ctrl+R uchun)
    // ==========================================
    const form = document.querySelector('form');
    // Saqlanishi kerak bo'lgan elementlar id ro'yxati (Xavfsizlik uchun parollar kiritilmaydi)
    const fieldsToSave = ['id_email', 'id_remember_me'];

    // Sahifa yuklanganda LocalStorage'dan ma'lumotlarni qayta tiklash
    fieldsToSave.forEach(id => {
        const element = document.getElementById(id);
        if (!element) return;

        const savedValue = localStorage.getItem(id);
        if (savedValue !== null) {
            if (element.type === 'checkbox') {
                element.checked = savedValue === 'true';
            } else {
                element.value = savedValue;
            }
        }
    });

    // Har bir maydonga ma'lumot yozilganda uni LocalStorage'ga yozib borish
    fieldsToSave.forEach(id => {
        const element = document.getElementById(id);
        if (!element) return;

        element.addEventListener('input', () => {
            if (element.type === 'checkbox') {
                localStorage.setItem(id, element.checked);
            } else {
                localStorage.setItem(id, element.value);
            }
        });
    });

    // Forma muvaffaqiyatli SUBMIT bo'lganda LocalStorage'ni tozalash
    form.addEventListener('submit', () => {
        fieldsToSave.forEach(id => {
            localStorage.removeItem(id);
        });
    });

});