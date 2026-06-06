document.addEventListener("DOMContentLoaded", function () {
    const btn = document.getElementById("resend-btn");

    if (!btn) return;

    let seconds = 60;
    btn.disabled = true;

    const interval = setInterval(() => {
        btn.innerText = `Qayta yuborish (${seconds})`;
        seconds--;

        if (seconds <= 0) {
            clearInterval(interval);
            btn.disabled = false;
            btn.innerText = "Qayta yuborish";
        }
    }, 1000);
});