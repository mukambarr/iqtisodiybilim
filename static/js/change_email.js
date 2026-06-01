document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('changeEmailForm');
    // Djangodan keladigan email inputini ismi (name) orqali topamiz
    const emailInput = document.querySelector('input[name="email"]');
    const cancelBtn = document.getElementById('btnCancel');

    // Boshqa sahifalar (login/register) bilan xotirada aralashib ketmasligi uchun maxsus kalit (key)
    const storageKey = 'change_email_value';

    // ==========================================
    // 1. LOCALSTORAGE'DAN QAYTA TIKLASH
    // ==========================================
    if (emailInput) {
        const savedEmail = localStorage.getItem(storageKey);
        if (savedEmail !== null) {
            emailInput.value = savedEmail;
        }

        // Foydalanuvchi har safar email yozganda xotiraga yozib borish
        emailInput.addEventListener('input', () => {
            localStorage.setItem(storageKey, emailInput.value);
        });
    }

    // Xotirani tozalash funksiyasi
    function clearEmailStorage() {
        localStorage.removeItem(storageKey);
    }

    // ==========================================
    // 2. FORM SUBMIT VA BEKOR QILIShDA TOZALASH
    // ==========================================
    if (form) {
        form.addEventListener('submit', clearEmailStorage);
    }

    if (cancelBtn) {
        cancelBtn.addEventListener('click', clearEmailStorage);
    }
});
