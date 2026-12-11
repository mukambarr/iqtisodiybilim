(() => {
    const form = document.querySelector("[data-currency-converter]");
    if (!form) return;

    const amountField = form.elements.namedItem("amount");
    const fromField = form.elements.namedItem("from");
    const toField = form.elements.namedItem("to");
    const output = form.querySelector("[data-conversion-result]");
    const format = new Intl.NumberFormat("uz-UZ", { maximumFractionDigits: 2 });

    function rateFor(select) {
        const option = select.selectedOptions[0];
        if (option.value === "UZS") return 1;
        return Number(option.dataset.rate);
    }

    function convert() {
        if (amountField.value.trim() === "") {
            output.textContent = "Miqdorni kiriting.";
            return;
        }
        const amount = Number(amountField.value);
        const fromRate = rateFor(fromField);
        const toRate = rateFor(toField);
        if (!Number.isFinite(amount) || amount < 0 || !Number.isFinite(fromRate) || !Number.isFinite(toRate) || toRate <= 0) {
            output.textContent = "Miqdor va valyutani tekshiring.";
            return;
        }
        const result = amount * fromRate / toRate;
        output.textContent = `${format.format(amount)} ${fromField.value} ≈ ${format.format(result)} ${toField.value}`;
    }

    [amountField, fromField, toField].forEach((field) => {
        field.addEventListener("input", convert);
        field.addEventListener("change", convert);
    });
    form.querySelector("[data-swap-currency]").addEventListener("click", () => {
        const previousFrom = fromField.value;
        fromField.value = toField.value;
        toField.value = previousFrom;
        convert();
    });
    form.addEventListener("submit", (event) => event.preventDefault());
    convert();
})();
