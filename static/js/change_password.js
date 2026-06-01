document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll('.toggle-password').forEach(el => {
        el.addEventListener('click', () => {
            const targetId = el.getAttribute('data-target');
            const input = document.getElementById(targetId);

            if (!input) return;

            input.type = input.type === 'password' ? 'text' : 'password';

            // optional: icon change
            el.textContent = input.type === 'password' ? '👁' : '🙈';
        });
    });
});