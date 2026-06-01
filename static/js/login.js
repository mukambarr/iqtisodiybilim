document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.querySelector('form');
    const passwordInput = document.getElementById('id_password');
    const togglePasswordBtn = document.getElementById('toggle_password_btn');

    // ==========================================
    // 1. PAROL KO'RSATISH / YASHIRISH
    // ==========================================
    if (togglePasswordBtn && passwordInput) {
        togglePasswordBtn.addEventListener('click', () => {
            const isPassword = passwordInput.type === 'password';
            passwordInput.type = isPassword ? 'text' : 'password';
            togglePasswordBtn.textContent = isPassword ? '🙈' : '👁';
        });
    }

    // ==========================================
    // 2. LOCALSTORAGE (Ctrl+R dan himoya)
    // ==========================================
    // Kirish formasida faqat email va remember_me saqlanadi (Parol saqlanmaydi!)
    const fieldsToSave = ['id_email', 'id_remember_me'];

    // Brauzer xotirasidan ma'lumotlarni tekshirib, formaga qayta tiklash
    fieldsToSave.forEach(id => {
        const element = document.getElementById(id);
        if (!element) return;

        const savedValue = localStorage.getItem('login_' + id); //  bilan chalkashmaslik uchun prefiks qo'shildi
        if (savedValue !== null) {
            if (element.type === 'checkbox') {
                element.checked = savedValue === 'true';
            } else {
                element.value = savedValue;
            }
        }
    });

    // Har safar foydalanuvchi biror narsa yozganda xotiraga yozib borish
    fieldsToSave.forEach(id => {
        const element = document.getElementById(id);
        if (!element) return;

        element.addEventListener('input', () => {
            if (element.type === 'checkbox') {
                localStorage.setItem('login_' + id, element.checked);
            } else {
                localStorage.setItem('login_' + id, element.value);
            }
        });
    });

    // Forma muvaffaqiyatli submit bo'lganda xotirani tozalash
    if (loginForm) {
        loginForm.addEventListener('submit', () => {
            fieldsToSave.forEach(id => {
                localStorage.removeItem('login_' + id);
            });
        });
    }
});