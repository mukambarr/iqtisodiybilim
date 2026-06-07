const form = document.getElementById('contactForm');

const fields = [
    'full_name',
    'instagram_username',
    'telegram_username',
    'phone_number',
    'subject',
    'email',
    'message',
];

// LOAD (page ochilganda)
window.addEventListener('load', () => {
    fields.forEach(field => {
        const value = localStorage.getItem(field);
        if (value) {
            document.getElementsByName(field)[0].value = value;
        }
    });
});

// SAVE (yozayotganda)
fields.forEach(field => {
    const input = document.getElementsByName(field)[0];

    input.addEventListener('input', () => {
        localStorage.setItem(field, input.value);
    });
});

// CLEAR (submit bo‘lganda)
form.addEventListener('submit', () => {
    fields.forEach(field => {
        localStorage.removeItem(field);
    });
});