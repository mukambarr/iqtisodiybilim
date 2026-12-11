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

    function calculateSavingsGoal(form) {
        const target = read(form, "target");
        const saved = read(form, "saved");
        const monthly = read(form, "monthly");
        const monthlyRate = read(form, "rate") / 100 / 12;

        if (target <= saved) {
            show(form, ["Maqsad summasi allaqachon yig‘ilgan puldan oshmaydi."]);
            return;
        }

        let months;
        if (monthlyRate === 0) {
            if (monthly === 0) {
                show(form, ["Foiz va oylik jamg‘arma nol bo‘lsa, maqsadga yetish muddatini hisoblab bo‘lmaydi."]);
                return;
            }
            months = Math.ceil((target - saved) / monthly);
        } else {
            const monthlyContributionValue = monthly / monthlyRate;
            const startValue = saved + monthlyContributionValue;
            const targetValue = target + monthlyContributionValue;
            if (startValue <= 0 || targetValue <= startValue) {
                show(form, ["Kiritilgan qiymatlarni tekshiring."]);
                return;
            }
            months = Math.ceil(Math.log(targetValue / startValue) / Math.log1p(monthlyRate));
        }

        if (!Number.isFinite(months) || months > 12000) {
            show(form, ["Bu qiymatlar bilan maqsadga yetish muddati juda uzoq yoki hisoblab bo‘lmaydi."]);
            return;
        }

        const years = Math.floor(months / 12);
        const remainingMonths = months % 12;
        const duration = [years ? `${years} yil` : "", remainingMonths ? `${remainingMonths} oy` : ""]
            .filter(Boolean).join(" ") || "0 oy";
        const factor = Math.pow(1 + monthlyRate, months);
        const estimatedTotal = saved * factor + monthly * (monthlyRate === 0 ? months : (factor - 1) / monthlyRate);
        show(form, [
            `Taxminiy muddat: ${duration} (${months} oy)`,
            `Shu vaqt ichida kiritilgan pul: ${money(saved + monthly * months)}`,
            `Taxminiy yakuniy summa: ${money(estimatedTotal)}`,
        ]);
    }

    function calculateDebtBurden(form) {
        const income = read(form, "income");
        const existing = read(form, "existing");
        const proposed = read(form, "proposed");
        if (income <= 0) throw new Error("Oylik daromad noldan katta bo‘lishi kerak.");

        const currentRatio = existing / income * 100;
        const futurePayments = existing + proposed;
        const futureRatio = futurePayments / income * 100;
        show(form, [
            `Hozirgi to‘lovlar daromadning ${currentRatio.toFixed(1)}% ini tashkil qiladi.`,
            `Yangi to‘lov bilan jami: ${money(futurePayments)} (${futureRatio.toFixed(1)}%).`,
            `To‘lovlardan keyin qoladigan daromad: ${money(income - futurePayments)}.`,
        ]);
    }

    function calculateBreakEven(form) {
        const price = read(form, "price");
        const variableCost = read(form, "variableCost");
        const fixedCosts = read(form, "fixedCosts");
        const plannedUnits = read(form, "plannedUnits");
        const targetProfit = read(form, "targetProfit");
        const contribution = price - variableCost;
        if (contribution <= 0) {
            throw new Error("Bir dona narxi uning o‘zgaruvchan xarajatidan yuqori bo‘lishi kerak.");
        }

        const breakEvenUnits = Math.ceil(fixedCosts / contribution);
        const targetUnits = Math.ceil((fixedCosts + targetProfit) / contribution);
        const operatingResult = plannedUnits * contribution - fixedCosts;
        const lines = [
            `Bir donadan doimiy xarajatlarni qoplashga qoladi: ${money(contribution)} (${(contribution / price * 100).toFixed(1)}%).`,
            `Zararsizlik uchun: ${numberFormat.format(breakEvenUnits)} dona (taxminiy tushum ${money(breakEvenUnits * price)}).`,
            `Rejadagi ${numberFormat.format(plannedUnits)} donada taxminiy natija: ${money(operatingResult)}.`,
        ];
        if (targetProfit > 0) lines.push(`${money(targetProfit)} maqsadli foyda uchun: ${numberFormat.format(targetUnits)} dona.`);
        show(form, lines);
    }

    function calculateCashFlow(form) {
        const opening = read(form, "opening");
        const receipts = read(form, "receipts");
        const supplies = read(form, "supplies");
        const payroll = read(form, "payroll");
        const otherCosts = read(form, "otherCosts");
        const obligations = read(form, "obligations");
        const totalPayments = supplies + payroll + otherCosts + obligations;
        const netFlow = receipts - totalPayments;
        const closing = opening + netFlow;
        const lines = [
            `Kutilayotgan jami to‘lovlar: ${money(totalPayments)}.`,
            `Oyning sof pul oqimi: ${money(netFlow)}.`,
            `Oy oxiridagi taxminiy qoldiq: ${money(closing)}.`,
        ];
        if (closing < 0) lines.push(`Reja bo‘yicha ${money(Math.abs(closing))} yetishmaydi. Tushum va to‘lov muddatlarini qayta ko‘rib chiqing.`);
        show(form, lines);
    }

    const calculations = {
        savings: calculateSavings,
        loan: calculateLoan,
        inflation: calculateInflation,
        budget: calculateBudget,
        savingsGoal: calculateSavingsGoal,
        debtBurden: calculateDebtBurden,
        breakEven: calculateBreakEven,
        cashFlow: calculateCashFlow,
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
