(() => {
    const numberFormat = new Intl.NumberFormat("uz-UZ", { maximumFractionDigits: 0 });
    const money = (value) => `${numberFormat.format(Math.round(value))} so‘m`;

    function read(form, name) {
        const field = form.elements.namedItem(name);
        const value = Number(field && field.value);
        if (!Number.isFinite(value) || value < 0) {
            throw new Error("Iltimos, manfiy bo‘lmagan qiymat kiriting.");
        }
        return value;
    }

    function show(form, lines) {
        const output = form.querySelector("[data-result]");
        output.textContent = lines.join("\n");
    }

    function calculateSavings(form) {
        const principal = read(form, "principal");
        const monthly = read(form, "monthly");
        const annualRate = read(form, "rate") / 100;
        const months = Math.round(read(form, "years") * 12);
        const monthlyRate = annualRate / 12;
        const factor = Math.pow(1 + monthlyRate, months);
        const monthlyGrowth = monthlyRate === 0 ? months : (factor - 1) / monthlyRate;
        const total = principal * factor + monthly * monthlyGrowth;
        const contributed = principal + monthly * months;
        show(form, [
            `Taxminiy yakuniy summa: ${money(total)}`,
            `Kiritilgan jami pul: ${money(contributed)}`,
            `Hisoblangan o‘sish: ${money(Math.max(0, total - contributed))}`,
        ]);
    }

    function calculateLoan(form) {
        const principal = read(form, "principal");
        const annualRate = read(form, "rate") / 100;
        const months = Math.round(read(form, "months"));
        if (principal <= 0 || months <= 0) {
            throw new Error("Kredit summasi va muddat noldan katta bo‘lishi kerak.");
        }
        const monthlyRate = annualRate / 12;
        const payment = monthlyRate === 0
            ? principal / months
            : principal * monthlyRate / (1 - Math.pow(1 + monthlyRate, -months));
        const total = payment * months;
        show(form, [
            `Taxminiy oylik to‘lov: ${money(payment)}`,
            `Jami to‘lov: ${money(total)}`,
            `Jami foiz: ${money(Math.max(0, total - principal))}`,
        ]);
    }

    function calculateInflation(form) {
        const amount = read(form, "amount");
        const annualRate = read(form, "rate") / 100;
        const years = read(form, "years");
        const factor = Math.pow(1 + annualRate, years);
        const futurePower = amount / factor;
        const preservingAmount = amount * factor;
        show(form, [
            `Kelajakdagi xarid quvvati: ${money(futurePower)} (bugungi pul bilan)`,
            `Shu xarid quvvatini saqlash uchun kerak bo‘ladigan summa: ${money(preservingAmount)}`,
        ]);
    }

    function calculateBudget(form) {
        const income = read(form, "income");
        const needs = read(form, "needs");
        const wants = read(form, "wants");
        const savings = read(form, "savings");
        const total = needs + wants + savings;
        if (Math.abs(total - 100) > 0.001) {
            throw new Error(`Foizlar yig‘indisi ${total}% bo‘ldi. Uchala qiymat jami 100% bo‘lsin.`);
        }
        show(form, [
            `Zarur xarajatlar (${needs}%): ${money(income * needs / 100)}`,
            `Boshqa xarajatlar (${wants}%): ${money(income * wants / 100)}`,
            `Jamg‘arma (${savings}%): ${money(income * savings / 100)}`,
        ]);
    }

    const calculations = {
        savings: calculateSavings,
        loan: calculateLoan,
        inflation: calculateInflation,
        budget: calculateBudget,
    };

    document.querySelectorAll("[data-calculator]").forEach((form) => {
        const calculate = () => {
            try {
                calculations[form.dataset.calculator](form);
            } catch (error) {
                show(form, [error.message || "Qiymatlarni tekshirib qayta urinib ko‘ring."]);
            }
        };
        form.addEventListener("submit", (event) => {
            event.preventDefault();
            calculate();
        });
        calculate();
    });
})();
