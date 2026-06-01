document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('commentForm');

    // Django avtomatik yaratadigan name atributlari orqali elementlarni topamiz
    const rateSelect = document.querySelector('select[name="rate"]');
    const commentTextarea = document.querySelector('textarea[name="comment"]');

    // Boshqa sahifalar bilan xotirada aralashib ketmasligi uchun unikal kalitlar (keys)
    const storageKeys = {
        rate: 'comment_rate_value',
        comment: 'comment_text_value'
    };

    // ==========================================
    // 1. LOCALSTORAGE'DAN QAYTA TIKLASH
    // ==========================================

    // Baholash (Select) qiymatini tiklash
    if (rateSelect) {
        const savedRate = localStorage.getItem(storageKeys.rate);
        if (savedRate !== null) {
            rateSelect.value = savedRate;
        }
        // Foydalanuvchi bahoni o'zgartirganda saqlash
        rateSelect.addEventListener('change', () => {
            localStorage.setItem(storageKeys.rate, rateSelect.value);
        });
    }

    // Sharh matnini (Textarea) tiklash
    if (commentTextarea) {
        const savedComment = localStorage.getItem(storageKeys.comment);
        if (savedComment !== null) {
            commentTextarea.value = savedComment;
        }
        // Foydalanuvchi matn yozayotganda saqlash
        commentTextarea.addEventListener('input', () => {
            localStorage.setItem(storageKeys.comment, commentTextarea.value);
        });
    }

    // ==========================================
    // 2. FORMA YUBORILGANDA XOTIRANI TOZALASH
    // ==========================================
    if (form) {
        form.addEventListener('submit', () => {
            localStorage.removeItem(storageKeys.rate);
            localStorage.removeItem(storageKeys.comment);
        });
    }
});