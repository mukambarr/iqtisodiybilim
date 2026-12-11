(() => {
    const LANG_KEY = "ib-language";
    const THEME_KEY = "ib-theme";
    const languageTrigger = document.getElementById("languageTrigger");
    const languageMenu = document.getElementById("languageMenu");
    const languageOptions = Array.from(document.querySelectorAll("[data-language-choice]"));
    const themeButton = document.getElementById("themeToggle");
    const languageNotice = document.querySelector("[data-language-content-notice]");
    if (!languageTrigger || !languageMenu || !themeButton || !languageOptions.length) return;

    const languageCodes = { uz: "UZL", "uz-alt": "UZ", ru: "RU", en: "EN" };
    const languageNames = { uz: "O'zbekcha", "uz-alt": "Özbekça", ru: "Русский", en: "English" };
    const currentLanguage = () => document.documentElement.dataset.language || "uz";

    function closeLanguageMenu(returnFocus = false) {
        languageMenu.hidden = true;
        languageTrigger.setAttribute("aria-expanded", "false");
        if (returnFocus) languageTrigger.focus();
    }

    function chooseLanguage(language, closeMenu = true) {
        const valid = ["uz", "uz-alt", "en", "ru"].includes(language) ? language : "uz";
        try { localStorage.setItem(LANG_KEY, valid); } catch (_) {}
        applyLanguage(valid);
        if (closeMenu) closeLanguageMenu(true);
    }

    languageTrigger.addEventListener("click", () => {
        const opening = languageMenu.hidden;
        languageMenu.hidden = !opening;
        languageTrigger.setAttribute("aria-expanded", String(opening));
        if (opening) {
            const selected = languageOptions.find((option) => option.getAttribute("aria-checked") === "true");
            selected?.focus();
        }
    });

    languageOptions.forEach((option) => {
        option.addEventListener("click", () => chooseLanguage(option.dataset.languageChoice));
        option.addEventListener("keydown", (event) => {
            const index = languageOptions.indexOf(option);
            let nextIndex = index;
            if (event.key === "ArrowDown" || event.key === "ArrowRight") nextIndex = (index + 1) % languageOptions.length;
            else if (event.key === "ArrowUp" || event.key === "ArrowLeft") nextIndex = (index - 1 + languageOptions.length) % languageOptions.length;
            else if (event.key === "Home") nextIndex = 0;
            else if (event.key === "End") nextIndex = languageOptions.length - 1;
            else return;
            event.preventDefault();
            languageOptions[nextIndex].focus();
            chooseLanguage(languageOptions[nextIndex].dataset.languageChoice, false);
        });
    });

    document.addEventListener("pointerdown", (event) => {
        if (!event.target.closest(".language-picker")) closeLanguageMenu();
    });
    document.addEventListener("focusin", (event) => {
        if (!event.target.closest(".language-picker")) closeLanguageMenu();
    });
    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape" && !languageMenu.hidden) closeLanguageMenu(true);
    });

    const englishPairs = [
        ["IqtisodiyBilim | Moliya, biznes va iqtisodiy tahlil", "IqtisodiyBilim | Finance, business, and economic analysis"],
        ["Iqtisodiyot, moliya, investitsiya va biznes bo'yicha sodda tildagi maqolalar va tahlillar.", "Clear articles and analysis about economics, finance, investment, and business."],
        ["Iqtisodiyot, moliya va biznes bo'yicha sodda tildagi maqolalar.", "Clear articles about economics, finance, and business."],
        ["Amaliy vositalar | IqtisodiyBilim", "Practical tools | IqtisodiyBilim"], ["Iqtisodiy kalkulyatorlar | IqtisodiyBilim", "Financial calculators | IqtisodiyBilim"], ["Iqtisodiy ko'rsatkichlar | IqtisodiyBilim", "Economic indicators | IqtisodiyBilim"], ["Iqtisodiy mini-testlar | IqtisodiyBilim", "Economics quizzes | IqtisodiyBilim"], ["Iqtisodiy lug'at | IqtisodiyBilim", "Economics glossary | IqtisodiyBilim"], ["Pulni boshqarish bo'yicha qo'llanma | IqtisodiyBilim", "Money management guide | IqtisodiyBilim"],
        ["Bosh sahifa", "Home"], ["Raqamlar ortidagi", "Understand economics behind the"], ["iqtisodiyotni", "numbers."], ["anglang.", ""], ["Biz bilan", "Get in touch with"], ["bog'laning", "us"],
        ["Iqtisodiy", "Financial"], ["kalkulyatorlar.", "calculators."], ["Bilimingizni", "Test"], ["sinang.", "your knowledge."], ["Pulni boshqarish", "Money management"], ["yo'li.", "guide."],
        ["Kutubxona", "Library"], ["Barcha  maqolalar", "All articles"], ["Iqtisodiyot, moliya, investitsiya va biznes bo'yicha sifatli va amaliy maqolalar", "Practical articles on economics, finance, investment, and business"],
        ["Tozalash", "Clear"], ["So'nggi maqolalar", "Latest articles"], ["ta maqola", "articles"], ["ta maqola shu kategoriyada", "articles in this category"], ["daqiqa o'qish", "min read"], ["ko'rishlar", "views"], ["Hali baho berilmagan", "Not rated yet"],
        ["Maqola topilmadi", "No articles found"], ["Boshqa so'z bilan qidiring yoki filtrni tozalab, barcha maqolalarni ko'ring.", "Try another search or clear the filters to view all articles."], ["Filtrlarni tozalash", "Clear filters"], ["Yangi maqolalar tayyorlanmoqda", "New articles are in the works"], ["Hozircha bu bo'limda maqola yo'q. Yangi materiallar joylanganda shu yerda ko'rinadi.", "There are no articles in this section yet. New material will appear here when published."], ["Bosh sahifaga qaytish", "Back to home"], ["Maqolalar joylangach, mavzular shu yerda chiqadi.", "Topics will appear here once articles are published."], ["Teglar", "Tags"], ["Hozircha teglar qo'shilmagan.", "No tags have been added yet."],
        ["Bizning  so'nggi tadbirlar  bilan tanishing", "Explore our latest events"], ["O'quv seminarlar, uchrashuvlar va iqtisodiy tadbirlar haqida", "Updates about workshops, meetings, and economic events"], ["so'nggi ma'lumotlar", "and news"], ["Rasm mavjud emas", "No image available"], ["Tadbirni ko'rish", "View event"], ["Hozirda tadbirlar mavjud emas", "There are no events at the moment"], ["Tadbirlar", "Events"], ["Tavsif mavjud emas", "No description available"], ["Orqaga qaytish", "Go back"],
        ["Kategoriya", "Category"], ["Ushbu kategoriyadagi sifatli maqolalar va amaliy tahlillar", "Practical articles and analysis in this category"], ["maqolalari", "articles"], ["Maqolani ko'rish", "View article"], ["Mazkur kategoriyada maqolalar mavjud emas", "There are no articles in this category"], ["Boshqa kategoriyalardagi maqolalarni ko'rishingiz mumkin", "You can browse articles in other categories"], ["Maqolalarni ko'rish", "Browse articles"], ["Eng ommabop maqolalar", "Most popular articles"], ["Boshqa kategoriyalar", "Other categories"], ["Hozirda kategoriyalar mavjud emas", "There are no categories at the moment"],
        ["Iqtisodiy bilimlarni  har kim uchun  sodda qilib yetkazamiz", "We make economic knowledge accessible to everyone"], ["Maqsadimiz - iqtisodiyot, moliya va investitsiyalarni tushunarli, amaliy va real hayotga yaqin qilib yetkazish", "Our goal is to make economics, finance, and investment clear, practical, and relevant to everyday life."], ["Biz kimmiz?", "Who are we?"], ["Bizning hikoyamiz", "Our story"], ["iqtisodiybilim.uz  O'zbekistonda iqtisodiy savodxonlikni oshirishga qaratilgan mustaqil platformadir", "iqtisodiybilim.uz is an independent platform working to improve economic literacy in Uzbekistan."], ["Biz murakkab iqtisodiy tushunchalarni sodda misollar va real hayotiy vaziyatlar orqali", "We explain complex economic ideas through simple examples and real-life situations."], ["tushuntiramiz. Maqsad - bilimni faqat o'qish emas, balki amalda qo'llash", "Our goal is not only to read about knowledge, but to put it into practice."], ["Platformamiz doimiy ravishda yangilanib boradi va foydalanuvchilarga eng so'nggi iqtisodiy", "We continually update the platform and aim to provide readers with current economic"], ["tahlillar hamda amaliy bilimlarni yetkazishga intiladi", "analysis and practical knowledge."], ["Bizning vazifamiz", "Our mission"], ["Murakkab iqtisodiy tushunchalarni har kim tushunadigan darajada soddalashtiramiz", "We make complex economic ideas understandable to everyone."], ["O'quvchilarga real hayotda qo'llaniladigan bilimlarni yetkazamiz", "We share knowledge that readers can use in real life."], ["Ochiq, to'g'ri va ishonchli kontent yaratamiz", "We create open, accurate, and trustworthy content."], ["Ish tamoyillarimiz", "Our principles"], ["Har bir maqola tekshirilgan manba va real ma'lumotlar asosida tayyorlanadi", "Every article is based on verified sources and real data."], ["Platforma va kontent sifatini o'quvchilar fikri asosida muntazam yaxshilab boramiz", "We regularly improve the platform and its content using reader feedback."], ["Har kim, har qanday darajada bilim olishi mumkin bo'lgan ochiq muhit yaratamiz", "We create an open space where anyone can learn at any level."],
        ["Biz bilan  bog'laning", "Get in touch"], ["Savol, taklif yoki hamkorlik bo'yicha yozing - imkon qadar tez javob beramiz", "Send us a question, suggestion, or partnership request. We will reply as soon as possible."], ["Aloqa ma'lumotlari", "Contact information"], ["1 ish kuni  ichida javob beramiz - dam olish kunlari hisobga kirmaydi", "We usually reply within 1 business day, excluding weekends."], ["Xabar yuborish", "Send a message"], ["Xabarni yuborish", "Send message"],
        ["Saqlangan maqolalar", "Saved articles"], ["Keyinroq o'qish uchun saqlagan maqolalaringiz", "Articles you saved to read later"], ["Maqolani ko'rish", "View article"], ["Olib tashlash", "Remove"], ["Saqlangan:", "Saved:"], ["Hozirda saqlangan maqolalar mavjud emas", "You have no saved articles yet"], ["Maqolalarni o'qiyotganda saqlash tugmasini bosing -", "Select the save button while reading an article —"], ["ular shu yerda to'planadi", "and it will appear here."], ["Profilni tahrirlash", "Edit profile"], ["Hisobni o'chirish", "Delete account"], ["Mening profilim", "My profile"], ["Hisobingiz va faolligingiz haqida ma'lumot", "Information about your account and activity"], ["Familiya", "Last name"], ["Bio", "Bio"], ["A'zo bo'lgan sana", "Member since"], ["Profilni  tahrirlash", "Edit your profile"], ["Shaxsiy ma'lumotlaringizni yangilab boring va profilingizni to'liq qiling", "Keep your personal details up to date and complete your profile."], ["Profil rasmini o'zgartirish", "Change profile photo"], ["Rasm tanlash", "Choose image"], ["Shaxsiy ma'lumotlar", "Personal information"], ["Saqlash", "Save"], ["Bekor qilish", "Cancel"],
        ["Yangi hisob", "New account"], ["Hisob yaratish", "Create your account"], ["iqtisodiybilim.uz  platformasiga qo'shiling", "Join iqtisodiybilim.uz"], ["va iqtisodiy bilimlarni o'rganishni boshlang", "and start learning about economics."], ["Kamida 6 belgidan iborat bo'lishi kerak", "Must contain at least 6 characters"], ["Hisobingiz bormi?", "Already have an account?"],
        ["Xatolik kodi 404", "Error 404"], ["Siz izlagan sahifa topilmadi", "We couldn't find that page"], ["Ushbu sahifa mavjud emas yoki ko'chirilgan.", "This page may have moved or no longer exists."], ["Uyga qaytish", "Go home"], ["Foydali bo'limlar", "Useful links"],
        ["Ayrim sahifalar, maqola, tadbir va o'quv materiallari asl o'zbekcha matnda qolishi mumkin.", "Some pages, articles, event announcements, and learning materials may still be in Uzbek."],
        ["Asosiy kontentga o'tish", "Skip to main content"], ["Menyuni ochish", "Open menu"], ["Menyuni yopish", "Close menu"],
        ["Sayt tili", "Site language"], ["Sayt sozlamalari", "Site settings"], ["Light rejimga o'tish", "Switch to light mode"], ["Dark rejimga o'tish", "Switch to dark mode"],
        ["Uy", "Home"], ["Haqimizda", "About"], ["Maqolalar", "Articles"], ["Vositalar", "Tools"], ["Tadbirlar", "Events"], ["Aloqa", "Contact"],
        ["Profilim", "My profile"], ["Chiqish", "Log out"], ["Boshlash", "Get started"], ["Kirish", "Sign in"], ["Hisobga kirish", "Sign in to your account"],
        ["Ro'yxatdan o'ting", "Create an account"], ["Ro'yxatdan o'tish", "Create an account"], ["Sahifalar", "Pages"], ["Aloqa formasi", "Contact form"],
        ["Amaliy vositalar", "Practical tools"], ["Barcha vositalar", "All tools"], ["Barcha huquqlar himoyalangan", "All rights reserved"],
        ["Iqtisodiyot va moliya platformasi", "Economics and finance platform"], ["Raqamlar ortidagi iqtisodiyotni anglang.", "Understand the economics behind the numbers."], ["Iqtisodiyotni", "Explore"], ["sinab ko'ring.", "economics."],
        ["Moliya, biznes, investitsiya va iqtisodiy jarayonlarni sodda tilda tushuntiradigan maqolalar, tahlillar va bilimlar maydoni.", "Articles and analysis that explain finance, business, investment, and the economy in clear language."],
        ["Maqolalarni o'qish", "Read articles"], ["Platforma haqida", "About the platform"], ["Yaxshi qarorlar yaxshi tushunchadan boshlanadi.", "Better decisions start with understanding."],
        ["Murakkab iqtisodiy g'oyalarni kundalik hayot bilan bog'laymiz.", "We connect complex economic ideas to everyday life."], ["Amaliy bilimlar", "Practical learning"], ["Bilimni qo'llab ko'ring", "Put your knowledge to work"],
        ["Kalkulyatorlar", "Calculators"], ["Mini-testlar", "Quick quizzes"], ["Iqtisodiy lug'at", "Economics glossary"], ["Kurs va konvertor", "Rates and converter"], ["O'rganish yo'li", "Learning guide"],
        ["Muhim material", "Featured"], ["Diqqat markazida", "In focus"], ["Barcha maqolalar", "All articles"], ["Yangi bilimlar", "New insights"], ["So'nggi maqolalar", "Latest articles"],
        ["Barchasini ko'rish", "View all"], ["Ko'p mutolaa qilingan", "Most read"], ["Ommabop maqolalar", "Popular articles"], ["Mavzular xaritasi", "Explore topics"],
        ["Kategoriyalar", "Categories"], ["Hamjamiyat", "Community"], ["So'nggi tadbirlar", "Upcoming events"], ["Barcha tadbirlar", "All events"], ["Mavzular bo'yicha teglar", "Topics"],
        ["Iqtisodiy fikrlashni rivojlantiring.", "Build your economic thinking."], ["Har bir maqola yangi tushuncha, har bir tahlil esa dunyoga boshqacha qarash imkoniyatidir.", "Every article offers a new idea; every analysis, a new way to see the world."], ["O'qishni boshlash", "Start reading"],
        ["Hozircha maqolalar mavjud emas.", "There are no articles yet."], ["Yangi maqolalar tez orada joylanadi.", "New articles will be published soon."], ["Hozircha kategoriyalar mavjud emas.", "There are no categories yet."],
        ["Hozircha rejalashtirilgan tadbirlar yo'q.", "There are no upcoming events yet."], ["Teglar hozircha mavjud emas.", "No tags yet."], ["ko'rish", "views"],
        ["Iqtisodiyotni sinab ko'ring.", "Explore economics."], ["BILIMNI AMALDA QO'LLANG", "PUT KNOWLEDGE INTO PRACTICE"], ["Mablag'ni hisoblang, bilimingizni tekshiring va iqtisodiy atamalarni sodda misollar bilan o'rganing.", "Run calculations, test your knowledge, and learn economic terms through simple examples."],
        ["HISOB-KITOB", "CALCULATIONS"], ["Iqtisodiy kalkulyatorlar", "Financial calculators"], ["Kredit to'lovi, jamg'arma o'sishi, inflyatsiya va oilaviy budjetni taxminiy hisoblang.", "Estimate loan payments, savings growth, inflation, and a household budget."], ["Kalkulyatorlarni ochish", "Open calculators"],
        ["5 TA SAVOL", "5 QUESTIONS"], ["Mini-testlar", "Quick quizzes"], ["Iqtisodiyot, moliya yoki biznes bo'yicha savollarga javob bering va izohini o'qing.", "Answer questions about economics, finance, or business and read the explanations."], ["Testni boshlash", "Start quiz"],
        ["SODDA TA'RIFLAR", "PLAIN-LANGUAGE DEFINITIONS"], ["Bozor, pul va biznesga oid tushunchalarni qidiring, tegishli so'zlar bilan bog'lang.", "Search terms about markets, money, and business, and explore related words."], ["Lug'atni ko'rish", "Browse glossary"],
        ["RASMIY MANBALAR", "OFFICIAL SOURCES"], ["Iqtisodiy ko'rsatkichlar", "Economic indicators"], ["Markaziy bank kurslarini ko'ring, valyutani so'mga yoki boshqa kursga aylantiring va rasmiy statistikani toping.", "View Central Bank rates, convert currencies, and find official statistics."], ["Ko'rsatkichlarni ochish", "View indicators"],
        ["BOSHLASH UCHUN", "GET STARTED"], ["Pulni boshqarish yo'li", "Money management guide"], ["Budjet tuzish, jamg'arish, kreditni solishtirish va raqamli xavfsizlik bo'yicha qisqa qo'llanmalar.", "Short guides to budgeting, saving, comparing loans, and staying safe online."], ["Qo'llanmalarni ochish", "Open guides"],
        ["O'rganish usuli:", "How to learn:"], ["kalkulyatordagi sonlarni o'zgartirib ko'ring, so'ng mavzuga oid testni bajaring.", "change the calculator values, then take a quiz on the topic."],
        ["Qiymatlarni o'zgartirib, natijaga qaysi omillar ta'sir qilishini ko'ring.", "Change the values to see which factors affect the result."], ["HISOB-KITOBNI TUSHUNING", "UNDERSTAND THE NUMBERS"], ["Iqtisodiy kalkulyatorlar.", "Financial calculators."], ["Oilaviy moliya va kichik biznesdagi rejalaringizni taxminiy hisoblang.", "Estimate household finances and small-business plans."],
        ["JAMG'ARMA", "SAVINGS"], ["Jamg'arma qancha bo'ladi?", "How much could savings grow?"], ["Boshlang'ich pul, har oylik qo'shimcha va taxminiy yillik foizni kiriting.", "Enter a starting amount, monthly contributions, and an estimated annual rate."],
        ["Boshlang'ich summa, so'm", "Starting amount, UZS"], ["Har oy qo'shiladigan summa, so'm", "Monthly contribution, UZS"], ["Yillik foiz, %", "Annual rate, %"], ["Muddat, yil", "Term, years"], ["Hisoblash", "Calculate"],
        ["Oylik qo'shimcha har oy oxirida kiritiladi, foiz esa oyma-oy hisoblanadi.", "Monthly contributions are added at the end of each month; interest is compounded monthly."],
        ["KREDIT", "LOAN"], ["Taxminiy oylik to'lov", "Estimated monthly payment"], ["Annuitet usulidagi hisob. Bank komissiyasi, sug'urta va alohida shartlar kiritilmagan.", "Annuity estimate. Bank fees, insurance, and special terms are not included."], ["Kredit summasi, so'm", "Loan amount, UZS"], ["Muddat, oy", "Term, months"],
        ["Bu ta'limiy taxmin. Haqiqiy to'lovni bank shartnomasi belgilaydi.", "This is an educational estimate. The bank contract determines the actual payment."],
        ["INFLYATSIYA", "INFLATION"], ["Pulning xarid quvvati", "Purchasing power"], ["Narxlar ko'tarilsa, bugungi pul miqdorining kelajakdagi xarid quvvati qanday bo'lishini ko'ring.", "See how rising prices can affect the future purchasing power of today's money."], ["Bugungi summa, so'm", "Amount today, UZS"], ["Yillik inflyatsiya, %", "Annual inflation, %"], ["Davr, yil", "Period, years"],
        ["Inflyatsiya foizi o'zgarmas deb olingan soddalashtirilgan hisob.", "A simplified estimate that assumes a constant inflation rate."],
        ["OILAVIY BUDJET", "HOUSEHOLD BUDGET"], ["Daromadni taqsimlang", "Plan your income"], ["Foizlarni kiriting. Uch bo'lim yig'indisi 100% bo'lishi kerak.", "Enter percentages. The three categories must add up to 100%."], ["Oylik daromad, so'm", "Monthly income, UZS"], ["Zarur, %", "Needs, %"], ["Xohish, %", "Wants, %"], ["Jamg'arma, %", "Savings, %"], ["Zarur xarajatlar", "Needs"], ["Boshqa xarajatlar", "Wants"], ["Jamg'arma", "Savings"], ["50/30/20 — faqat namunaviy taqsimot. O'z ehtiyojingizga moslang.", "The 50/30/20 split is only an example. Adapt it to your needs."],
        ["MAQSADLI JAMG'ARMA", "SAVINGS GOAL"], ["Maqsadga qancha vaqtda yetaman?", "How long to reach my goal?"], ["Maqsad summasi, yig'ilgan pul va oyma-oy ajratadigan mablag'ni kiriting.", "Enter your target, current savings, and monthly contribution."], ["Maqsad summasi, so'm", "Target amount, UZS"], ["Yig'ilgan pul, so'm", "Already saved, UZS"], ["Har oy ajratiladigan pul", "Monthly contribution"], ["Taxminiy yillik foiz, % (ixtiyoriy)", "Estimated annual rate, % (optional)"], ["Muddatni hisoblash", "Estimate the time"],
        ["Oylik qo'shimcha oy oxirida kiritiladi. Foiz o'zgarmaydi deb olingan taxmin; haqiqiy omonat shartlari boshqacha bo'lishi mumkin.", "Monthly contributions are added at month-end. The estimate assumes a constant rate; actual savings terms may differ."],
        ["QARZ YUKI", "DEBT BURDEN"], ["Kredit to'lovlari daromadning qancha qismini oladi?", "How much income goes to debt payments?"], ["Mavjud va rejalashtirilgan oylik kredit to'lovlarini birgalikda ko'ring.", "View current and planned monthly loan payments together."], ["Oylik qo'lga tegadigan daromad, so'm", "Monthly take-home income, UZS"], ["Hozirgi oylik qarz to'lovlari, so'm", "Current monthly debt payments, UZS"], ["Yangi kreditning taxminiy oylik to'lovi, so'm", "Estimated new monthly loan payment, UZS"], ["Yukni hisoblash", "Calculate debt burden"], ["Bu faqat nisbatni ko'rsatadi; hamma uchun bir xil xavfsiz foiz chegarasi yo'q. Bank qarori va oilaviy xarajatlar alohida baholanadi.", "This shows a ratio only; there is no single safe percentage for everyone. Banks and households assess other factors too."],
        ["KICHIK BIZNES", "SMALL BUSINESS"], ["Zararsizlik nuqtasi", "Break-even point"], ["Oylik doimiy xarajatlarni qoplash uchun mahsulotdan nechta sotish kerakligini taxmin qiling.", "Estimate how many units you need to sell to cover monthly fixed costs."], ["Bir dona sotuv narxi, so'm", "Selling price per unit, UZS"], ["Bir dona o'zgaruvchan xarajat, so'm", "Variable cost per unit, UZS"], ["Oylik doimiy xarajatlar, so'm", "Monthly fixed costs, UZS"], ["Rejadagi sotuv, dona", "Planned sales, units"], ["Maqsadli foyda, so'm", "Target profit, UZS"], ["Soddalashtirilgan hisob: soliq, chegirma, foiz va mavsumiy o'zgarishlar kiritilmagan.", "Simplified estimate: taxes, discounts, interest, and seasonal changes are not included."],
        ["AYLANMA MABLAG'", "WORKING CAPITAL"], ["Oylik pul oqimi rejasi", "Monthly cash-flow plan"], ["Kutilayotgan tushum va to'lovlardan keyin biznesda qancha pul qolishini ko'ring.", "Estimate how much cash remains after expected receipts and payments."], ["Oy boshidagi pul qoldig'i, so'm", "Opening cash balance, UZS"], ["Oy davomida kutilayotgan tushum, so'm", "Expected receipts this month, UZS"], ["Tovar va xomashyo, so'm", "Goods and materials, UZS"], ["Ish haqi, so'm", "Payroll, UZS"], ["Ijara va boshqa to'lovlar, so'm", "Rent and other payments, UZS"], ["Qarz va soliq to'lovlari, so'm", "Debt and tax payments, UZS"], ["Oyni rejalash", "Plan the month"], ["Bu pul oqimi taxmini, foyda yoki buxgalteriya hisobi emas. Haqiqiy tushum va to'lov sanalari farq qilishi mumkin.", "This is a cash-flow estimate, not profit or an accounting statement. Actual payment dates may differ."],
        ["Yakuniy summa", "Estimated final balance"], ["Kiritilgan jami pul", "Total contributed"], ["Hisoblangan o'sish", "Estimated growth"], ["Taxminiy oylik to'lov", "Estimated monthly payment"], ["Jami to'lov", "Total payments"], ["Jami foiz", "Total interest"], ["Kelajakdagi xarid quvvati", "Future purchasing power"], ["Shu xarid quvvatini saqlash uchun kerak bo'ladigan summa", "Amount needed to preserve the same purchasing power"], ["Foizlar yig'indisi", "Percentages total"], ["Foizlar yig'indisi", "Percentages total"], ["Maqsad summasi allaqachon yig'ilgan puldan oshmaydi.", "Your savings already meet or exceed this target."],
        ["Rejalash", "Planning"], ["Boshlash uchun", "Getting started"], ["Pulni boshqarish yo'li.", "Money management guide."], ["KUNDALIK MOLIYAVIY KO'NIKMALAR", "EVERYDAY MONEY SKILLS"], ["Qisqa amaliy qadamlar bilan daromad va xarajatni rejalang, maqsadli jamg'aring, kredit shartlarini solishtiring va raqamli firibgarlikdan ehtiyot bo'ling.", "Plan income and spending, save toward goals, compare loan terms, and stay alert to online scams with these practical steps."],
        ["01 · REJALASH", "01 · PLANNING"], ["Budjetni sodda boshlang", "Start with a simple budget"], ["Budjet — daromad va xarajatlarni oldindan ko'rib, maqsadlar uchun pul ajratish usuli.", "A budget helps you plan income and spending and set money aside for goals."], ["Bir oyda keladigan daromad manbalarini yozing.", "List your monthly income sources."], ["Majburiy xarajatlarni kundalik xarajatlardan ajrating.", "Separate essential bills from day-to-day spending."], ["Jamg'arma yoki muhim maqsad uchun qancha ajratishingizni belgilang.", "Choose how much to set aside for savings or an important goal."], ["Oy oxirida reja bilan haqiqiy xarajatni solishtirib, keyingi oyga moslang.", "Compare the plan with actual spending at month-end and adjust next month."], ["Budjet kalkulyatorini ochish", "Open budget calculator"],
        ["02 · JAMG'ARMA", "02 · SAVING"], ["Maqsadni summaga va muddatga aylantiring", "Set an amount and timeline for your goal"], ["Masalan, o'qish, zarur xarid yoki kutilmagan xarajat uchun kerakli summa va taxminiy muddatni belgilang.", "Set an amount and estimated timeline for a goal such as education, an essential purchase, or an unexpected expense."], ["Maqsad summasidan allaqachon yig'ilgan pulni ayiring.", "Subtract what you have already saved from your target."], ["Qolgan summani oylar soniga bo'lib, boshlang'ich oylik maqsadni toping.", "Divide the remaining amount by the number of months to get a starting monthly target."], ["Daromad o'zgarsa, planni qayta hisoblang; kichik va muntazam qadam ham foydali.", "Recalculate when income changes; small, regular steps can help."], ["Jamg'arma maqsadini hisoblash", "Calculate savings goal"],
        ["03 · KREDIT", "03 · LOANS"], ["Faqat oylik to'lovni emas, jami narxni solishtiring", "Compare the total cost, not just the monthly payment"], ["Kredit takliflarini ko'rganda foiz, muddat, komissiya, jami qaytariladigan summa va kechikish shartlarini birgalikda o'qing.", "When comparing loans, review the rate, term, fees, total repayment, and late-payment terms together."], ["Oylik to'lovni hozirgi daromad va boshqa qarz to'lovlari bilan birga hisoblang.", "Consider the payment alongside your income and other debts."], ["Shartnoma va to'lov jadvalidagi jami summani tekshiring.", "Check the total amount in the contract and payment schedule."], ["Shoshiltirish yoki tushunarsiz shart bo'lsa, hujjatni o'qib chiqish uchun vaqt oling.", "Take time to read the documents if you feel rushed or a term is unclear."], ["Qarz yukini hisoblash", "Calculate debt burden"],
        ["04 · KICHIK BIZNES", "04 · SMALL BUSINESS"], ["Pul oqimi va biznes hisobini tartibga soling", "Keep clear business and cash-flow records"], ["Sotuv tushumi foyda bilan bir xil emas. Xarajat va tushum sanalarini kuzatish aylanma mablag' qachon yetishmasligini oldindan ko'rsatishi mumkin.", "Sales revenue is not the same as profit. Tracking payment dates can help you anticipate working-capital gaps."], ["Shaxsiy pul va biznes pulini alohida hisobda yuriting.", "Keep personal and business money separate."], ["Har kuni tushum, tovar/xomashyo, ish haqi va boshqa to'lovlarni qayd qiling.", "Record receipts, goods and materials, payroll, and other payments each day."], ["Oylik daromad rejasidan tashqari to'lovlar qaysi kuni kelishini ham yozing.", "Track when payments are due, not only the monthly totals."], ["Bir dona mahsulotdan o'zgaruvchan xarajatlarni ayirib, doimiy xarajatni qoplash uchun kerakli sotuvni hisoblang.", "Subtract variable cost per unit from its price to estimate the sales needed to cover fixed costs."], ["Zararsizlik nuqtasini hisoblash", "Calculate break-even point"], ["Oylik pul oqimini rejalash", "Plan monthly cash flow"],
        ["05 · RAQAMLI XAVFSIZLIK", "05 · DIGITAL SAFETY"], ["Kod, parol va karta ma'lumotlarini himoya qiling", "Protect codes, passwords, and card details"], ["Notanish qo'ng'iroq, “mukofot”, yordam puli yoki shoshilinch “hisobingiz xavfda” xabari ehtiyotkorlik talab qiladi.", "Be cautious with unexpected calls, prizes, aid offers, or urgent claims that your account is at risk."], ["SMS tasdiqlash kodi, PIN, CVV va ilova parolini hech kimga aytmang.", "Never share SMS codes, your PIN, CVV, or app password."], ["Xabardagi shubhali havolani ochmang; tashkilotga uning rasmiy sayti yoki ilovasidagi aloqa orqali o'zingiz bog'laning.", "Do not open suspicious links. Contact the organization through its official website or app."], ["Notanish odam yuborgan ilovani o'rnatmang va pulni “xavfsiz hisob”ga o'tkazmang.", "Do not install apps sent by strangers or move money to a so-called safe account."], ["Ma'lumotni aytib yuborgan bo'lsangiz, bankning rasmiy kanali orqali darhol murojaat qilib, kartani yoki kirishni bloklashni so'rang.", "If you shared sensitive information, contact your bank through an official channel and ask how to secure your card or account."], ["Xavfsizlik bo'yicha mini-testni yechish", "Take the safety quiz"],
        ["Eslatma:", "Note:"], ["bu materiallar umumiy ta'lim uchun. Bank mahsulotlarining shartlari farq qiladi; qaror qilishdan oldin rasmiy shartlarni o'qing. Kalkulyator natijalari taxminiy va hech qanday daromad yoki kredit tasdig'ini kafolatlamaydi.", "These materials are for general education. Bank product terms vary; read official terms before deciding. Calculator results are estimates and do not guarantee income or loan approval."], ["TEKSHIRILGAN MANBALAR", "VERIFIED SOURCES"], ["Rasmiy tavsiyalar", "Official guidance"],
        ["Valyuta kurslari", "Exchange rates"], ["SO'MGA NISBATAN", "AGAINST THE UZBEK SUM"], ["Kurs sanasi:", "Rate date:"], ["1", "1"], ["uchun rasmiy kurs", "official rate"], ["Valyutani hisoblang", "Convert currency"], ["Miqdor", "Amount"], ["Qaysi valyutadan", "From currency"], ["Qaysi valyutaga", "To currency"], ["Almashtirish", "Swap"], ["Markaziy bank sahifasida ko'ring", "View on the Central Bank website"], ["Rasmiy kurs hisob-kitob va hisobotlar uchun belgilanadi; banklarning valyuta sotib olish yoki sotish narxi bundan farq qilishi mumkin.", "The official rate is set for calculations and reporting; banks' buying and selling rates may differ."], ["Natija", "Result"], ["Yana kuzatish mumkin", "Other indicators"], ["Asosiy stavka", "Policy rate"], ["Inflyatsiya va narxlar", "Inflation and prices"], ["Rasmiy sahifani ochish", "Open official page"], ["Rasmiy statistikani ochish", "View official statistics"], ["Kurslarni hozir olib bo'lmadi.", "Exchange rates are temporarily unavailable."],
        ["Testni boshlash", "Start quiz"], ["Mavzu", "Topic"], ["Aralash mavzular", "Mixed topics"], ["Iqtisodiyot", "Economics"], ["Moliya", "Finance"], ["Biznes", "Business"], ["Raqamli xavfsizlik", "Digital safety"], ["Savol", "Question"], ["Keyingi savol", "Next question"], ["Natijani ko'rish", "See results"], ["TEST YAKUNLANDI", "QUIZ COMPLETE"], ["Yana bir test", "Try another quiz"], ["Savollar umumiy tushunchalarni o'rganish uchun tuzilgan.", "These questions are designed to teach general concepts."], ["Javob variantlari", "Answer choices"],
        ["Qidirish", "Search"], ["Qidirish...", "Search..."], ["Atama yoki ta'rif bo'yicha qidiring", "Search terms or definitions"], ["Barcha bo'limlar", "All categories"], ["Atamalar", "Terms"], ["Natijalar", "Results"], ["Hech narsa topilmadi.", "No results found."], ["Valyuta kursi", "Exchange rate"], ["Xarid quvvati", "Purchasing power"], ["Pul oqimi", "Cash flow"], ["Zararsizlik nuqtasi", "Break-even point"], ["Aylanma mablag'", "Working capital"],
        ["Uy", "Home"], ["Maqolalar topilmadi.", "No articles found."], ["Natijalar topilmadi.", "No results found."], ["Maqolalarni qidirish", "Search articles"], ["Barcha mavzular", "All topics"], ["Saralash", "Sort"], ["Eng yangi", "Newest"], ["Eng ko'p o'qilgan", "Most read"], ["Batafsil", "Read more"], ["Oldingi", "Previous"], ["Keyingi", "Next"], ["Sahifa", "Page"], ["Tadbir topilmadi.", "No events found."], ["Hozircha tadbirlar mavjud emas.", "There are no events yet."],
        ["Aloqa", "Contact"], ["Biz bilan bog'laning", "Get in touch"], ["Savol, taklif yoki hamkorlik bo'yicha yozing - imkon qadar tez javob beramiz", "Send us a question, suggestion, or partnership request. We will reply as soon as possible."], ["Aloqa ma'lumotlari", "Contact information"], ["Xabar yuborish", "Send a message"], ["Xabarni yuborish", "Send message"], ["1 ish kuni", "1 business day"], ["ichida javob beramiz - dam olish kunlari hisobga kirmaydi", "is our usual reply time, excluding weekends."], ["Ism", "Name"], ["To'liq ism", "Full name"], ["Elektron pochta", "Email address"], ["Telefon", "Phone"], ["Xabar", "Message"], ["Mavzu", "Subject"],
        ["Xush kelibsiz", "Welcome back"], ["Hisobingizga kirib, iqtisodiy bilimlarni o'rganishni davom ettiring", "Sign in to continue learning about economics."], ["Parol", "Password"], ["Parolni ko'rsatish/yashirish", "Show or hide password"], ["Hisobingiz yo'qmi?", "Don't have an account?"],
        ["Sodda tushuntirish", "Clear explanations"], ["Amaliy foyda", "Practical value"], ["Ishonch", "Trust"], ["Tamoyillar", "Principles"], ["Ish tamoyillarimiz", "How we work"], ["Faktlarga asoslangan kontent", "Evidence-based content"], ["Doimiy o'sish", "Continuous improvement"], ["Ochiqlik", "Openness"],
        ["Asosiy stavka", "Policy rate"], ["Tannarx", "Unit cost"], ["Foyda", "Profit"], ["Daromad", "Income"], ["Xarajat", "Expense"], ["Kredit", "Loan"], ["Inflyatsiya", "Inflation"], ["Jamg'arma", "Savings"],
        ["Interfeys tarjima qilingan. Maqola, tadbir va ayrim o'quv materiallari o'zbek tilida qolishi mumkin.", "The interface is translated. Original articles, event announcements, and some learning content may still be in Uzbek."],
    ];

    const russianPairs = [
        ["IqtisodiyBilim | Moliya, biznes va iqtisodiy tahlil", "IqtisodiyBilim | Финансы, бизнес и экономическая аналитика"],
        ["Iqtisodiyot, moliya, investitsiya va biznes bo'yicha sodda tildagi maqolalar va tahlillar.", "Понятные статьи и аналитика об экономике, финансах, инвестициях и бизнесе."],
        ["Iqtisodiyot, moliya va biznes bo'yicha sodda tildagi maqolalar.", "Понятные статьи об экономике, финансах и бизнесе."],
        ["Amaliy vositalar | IqtisodiyBilim", "Практические инструменты | IqtisodiyBilim"], ["Iqtisodiy kalkulyatorlar | IqtisodiyBilim", "Финансовые калькуляторы | IqtisodiyBilim"], ["Iqtisodiy ko'rsatkichlar | IqtisodiyBilim", "Экономические показатели | IqtisodiyBilim"], ["Iqtisodiy mini-testlar | IqtisodiyBilim", "Тесты по экономике | IqtisodiyBilim"], ["Iqtisodiy lug'at | IqtisodiyBilim", "Экономический словарь | IqtisodiyBilim"], ["Pulni boshqarish bo'yicha qo'llanma | IqtisodiyBilim", "Руководство по управлению деньгами | IqtisodiyBilim"],
        ["Bosh sahifa", "Главная"], ["Raqamlar ortidagi", "Понимайте экономику"], ["iqtisodiyotni", "за цифрами."], ["anglang.", ""], ["Biz bilan", "Свяжитесь с"], ["bog'laning", "нами"],
        ["Iqtisodiy", "Финансовые"], ["kalkulyatorlar.", "калькуляторы."], ["Bilimingizni", "Проверьте"], ["sinang.", "свои знания."], ["Pulni boshqarish", "Управление деньгами"], ["yo'li.", "."],
        ["Kutubxona", "Библиотека"], ["Barcha  maqolalar", "Все статьи"], ["Iqtisodiyot, moliya, investitsiya va biznes bo'yicha sifatli va amaliy maqolalar", "Полезные и практичные статьи об экономике, финансах, инвестициях и бизнесе"],
        ["Tozalash", "Очистить"], ["So'nggi maqolalar", "Последние статьи"], ["ta maqola", "статей"], ["ta maqola shu kategoriyada", "статей в этой категории"], ["daqiqa o'qish", "мин. чтения"], ["ko'rishlar", "просмотров"], ["Hali baho berilmagan", "Пока нет оценок"],
        ["Maqola topilmadi", "Статьи не найдены"], ["Boshqa so'z bilan qidiring yoki filtrni tozalab, barcha maqolalarni ko'ring.", "Попробуйте другой запрос или сбросьте фильтры, чтобы увидеть все статьи."], ["Filtrlarni tozalash", "Сбросить фильтры"], ["Yangi maqolalar tayyorlanmoqda", "Готовятся новые статьи"], ["Hozircha bu bo'limda maqola yo'q. Yangi materiallar joylanganda shu yerda ko'rinadi.", "В этом разделе пока нет статей. Новые материалы появятся здесь после публикации."], ["Bosh sahifaga qaytish", "Вернуться на главную"], ["Maqolalar joylangach, mavzular shu yerda chiqadi.", "Темы появятся здесь после публикации статей."], ["Teglar", "Теги"], ["Hozircha teglar qo'shilmagan.", "Теги пока не добавлены."],
        ["Bizning  so'nggi tadbirlar  bilan tanishing", "Познакомьтесь с нашими последними событиями"], ["O'quv seminarlar, uchrashuvlar va iqtisodiy tadbirlar haqida", "Новости об обучающих семинарах, встречах и экономических мероприятиях"], ["so'nggi ma'lumotlar", "и последних событиях"], ["Rasm mavjud emas", "Изображение отсутствует"], ["Tadbirni ko'rish", "Посмотреть событие"], ["Hozirda tadbirlar mavjud emas", "Сейчас событий нет"], ["Tavsif mavjud emas", "Описание отсутствует"], ["Orqaga qaytish", "Назад"],
        ["Kategoriya", "Категория"], ["Ushbu kategoriyadagi sifatli maqolalar va amaliy tahlillar", "Полезные статьи и практическая аналитика в этой категории"], ["maqolalari", "статей"], ["Maqolani ko'rish", "Посмотреть статью"], ["Mazkur kategoriyada maqolalar mavjud emas", "В этой категории пока нет статей"], ["Boshqa kategoriyalardagi maqolalarni ko'rishingiz mumkin", "Вы можете посмотреть статьи в других категориях"], ["Maqolalarni ko'rish", "Посмотреть статьи"], ["Eng ommabop maqolalar", "Самые популярные статьи"], ["Boshqa kategoriyalar", "Другие категории"], ["Hozirda kategoriyalar mavjud emas", "Категорий пока нет"],
        ["Iqtisodiy bilimlarni  har kim uchun  sodda qilib yetkazamiz", "Мы просто объясняем экономические знания для каждого"], ["Maqsadimiz - iqtisodiyot, moliya va investitsiyalarni tushunarli, amaliy va real hayotga yaqin qilib yetkazish", "Наша цель — понятно, практично и близко к жизни рассказывать об экономике, финансах и инвестициях."], ["Biz kimmiz?", "Кто мы?"], ["Bizning hikoyamiz", "Наша история"], ["iqtisodiybilim.uz  O'zbekistonda iqtisodiy savodxonlikni oshirishga qaratilgan mustaqil platformadir", "iqtisodiybilim.uz — независимая платформа, которая помогает повышать финансовую грамотность в Узбекистане."], ["Biz murakkab iqtisodiy tushunchalarni sodda misollar va real hayotiy vaziyatlar orqali", "Мы объясняем сложные экономические понятия на простых примерах и жизненных ситуациях."], ["tushuntiramiz. Maqsad - bilimni faqat o'qish emas, balki amalda qo'llash", "Наша цель — не только читать о знаниях, но и применять их на практике."], ["Platformamiz doimiy ravishda yangilanib boradi va foydalanuvchilarga eng so'nggi iqtisodiy", "Мы регулярно обновляем платформу и стремимся делиться актуальными экономическими"], ["tahlillar hamda amaliy bilimlarni yetkazishga intiladi", "обзорами и практическими знаниями."], ["Bizning vazifamiz", "Наша миссия"], ["Murakkab iqtisodiy tushunchalarni har kim tushunadigan darajada soddalashtiramiz", "Мы объясняем сложные экономические понятия так, чтобы они были понятны каждому."], ["O'quvchilarga real hayotda qo'llaniladigan bilimlarni yetkazamiz", "Мы делимся знаниями, которые можно применять в жизни."], ["Ochiq, to'g'ri va ishonchli kontent yaratamiz", "Мы создаём открытые, точные и надёжные материалы."], ["Ish tamoyillarimiz", "Наши принципы работы"], ["Har bir maqola tekshirilgan manba va real ma'lumotlar asosida tayyorlanadi", "Каждая статья готовится на основе проверенных источников и фактических данных."], ["Platforma va kontent sifatini o'quvchilar fikri asosida muntazam yaxshilab boramiz", "Мы регулярно улучшаем платформу и материалы с учётом отзывов читателей."], ["Har kim, har qanday darajada bilim olishi mumkin bo'lgan ochiq muhit yaratamiz", "Мы создаём открытую среду, где каждый может учиться на своём уровне."],
        ["Biz bilan  bog'laning", "Свяжитесь с нами"], ["Savol, taklif yoki hamkorlik bo'yicha yozing - imkon qadar tez javob beramiz", "Напишите нам с вопросом, предложением или по поводу сотрудничества. Мы ответим как можно скорее."], ["Aloqa ma'lumotlari", "Контактная информация"], ["1 ish kuni  ichida javob beramiz - dam olish kunlari hisobga kirmaydi", "Обычно мы отвечаем в течение 1 рабочего дня, кроме выходных."], ["Xabar yuborish", "Отправить сообщение"], ["Xabarni yuborish", "Отправить сообщение"],
        ["Saqlangan maqolalar", "Сохранённые статьи"], ["Keyinroq o'qish uchun saqlagan maqolalaringiz", "Статьи, сохранённые для чтения позже"], ["Maqolani ko'rish", "Посмотреть статью"], ["Olib tashlash", "Удалить"], ["Saqlangan:", "Сохранено:"], ["Hozirda saqlangan maqolalar mavjud emas", "Сохранённых статей пока нет"], ["Maqolalarni o'qiyotganda saqlash tugmasini bosing -", "Нажимайте кнопку сохранения во время чтения статьи —"], ["ular shu yerda to'planadi", "и она появится здесь."], ["Profilni tahrirlash", "Редактировать профиль"], ["Hisobni o'chirish", "Удалить аккаунт"], ["Mening profilim", "Мой профиль"], ["Hisobingiz va faolligingiz haqida ma'lumot", "Информация об аккаунте и активности"], ["Familiya", "Фамилия"], ["Bio", "О себе"], ["A'zo bo'lgan sana", "Дата регистрации"], ["Profilni  tahrirlash", "Редактирование профиля"], ["Shaxsiy ma'lumotlaringizni yangilab boring va profilingizni to'liq qiling", "Обновите личные данные и заполните профиль."], ["Profil rasmini o'zgartirish", "Изменить фото профиля"], ["Rasm tanlash", "Выбрать изображение"], ["Shaxsiy ma'lumotlar", "Личные данные"], ["Saqlash", "Сохранить"], ["Bekor qilish", "Отмена"],
        ["Yangi hisob", "Новый аккаунт"], ["Hisob yaratish", "Создать аккаунт"], ["iqtisodiybilim.uz  platformasiga qo'shiling", "Присоединяйтесь к iqtisodiybilim.uz"], ["va iqtisodiy bilimlarni o'rganishni boshlang", "и начните изучать экономику."], ["Kamida 6 belgidan iborat bo'lishi kerak", "Не менее 6 символов"], ["Hisobingiz bormi?", "Уже есть аккаунт?"],
        ["Xatolik kodi 404", "Ошибка 404"], ["Siz izlagan sahifa topilmadi", "Страница не найдена"], ["Ushbu sahifa mavjud emas yoki ko'chirilgan.", "Страница не существует или была перемещена."], ["Uyga qaytish", "На главную"], ["Foydali bo'limlar", "Полезные разделы"],
        ["Ayrim sahifalar, maqola, tadbir va o'quv materiallari asl o'zbekcha matnda qolishi mumkin.", "Некоторые страницы, статьи, объявления о событиях и учебные материалы могут оставаться на узбекском языке."],
        ["Asosiy kontentga o'tish", "Перейти к основному содержимому"], ["Menyuni ochish", "Открыть меню"], ["Menyuni yopish", "Закрыть меню"],
        ["Sayt tili", "Язык сайта"], ["Sayt sozlamalari", "Настройки сайта"], ["Light rejimga o'tish", "Включить светлую тему"], ["Dark rejimga o'tish", "Включить тёмную тему"],
        ["Uy", "Главная"], ["Haqimizda", "О нас"], ["Maqolalar", "Статьи"], ["Vositalar", "Инструменты"], ["Tadbirlar", "События"], ["Aloqa", "Контакты"],
        ["Profilim", "Мой профиль"], ["Chiqish", "Выйти"], ["Boshlash", "Начать"], ["Kirish", "Войти"], ["Hisobga kirish", "Вход в аккаунт"],
        ["Ro'yxatdan o'ting", "Зарегистрироваться"], ["Ro'yxatdan o'tish", "Регистрация"], ["Sahifalar", "Страницы"], ["Aloqa formasi", "Форма обратной связи"],
        ["Amaliy vositalar", "Практические инструменты"], ["Barcha vositalar", "Все инструменты"], ["Barcha huquqlar himoyalangan", "Все права защищены"],
        ["Iqtisodiyot va moliya platformasi", "Платформа об экономике и финансах"], ["Raqamlar ortidagi iqtisodiyotni anglang.", "Понимайте экономику, стоящую за цифрами."], ["Iqtisodiyotni", "Изучайте"], ["sinab ko'ring.", "экономику на практике."],
        ["Moliya, biznes, investitsiya va iqtisodiy jarayonlarni sodda tilda tushuntiradigan maqolalar, tahlillar va bilimlar maydoni.", "Статьи и аналитика простым языком о финансах, бизнесе, инвестициях и экономике."],
        ["Maqolalarni o'qish", "Читать статьи"], ["Platforma haqida", "О платформе"], ["Yaxshi qarorlar yaxshi tushunchadan boshlanadi.", "Хорошие решения начинаются с понимания."],
        ["Murakkab iqtisodiy g'oyalarni kundalik hayot bilan bog'laymiz.", "Мы связываем сложные экономические идеи с повседневной жизнью."], ["Amaliy bilimlar", "Практические знания"], ["Bilimni qo'llab ko'ring", "Примените знания на практике"],
        ["Kalkulyatorlar", "Калькуляторы"], ["Mini-testlar", "Мини-тесты"], ["Iqtisodiy lug'at", "Экономический словарь"], ["Kurs va konvertor", "Курсы и конвертер"], ["O'rganish yo'li", "Учебный гид"],
        ["Muhim material", "Главный материал"], ["Diqqat markazida", "В центре внимания"], ["Barcha maqolalar", "Все статьи"], ["Yangi bilimlar", "Новые знания"], ["So'nggi maqolalar", "Последние статьи"],
        ["Barchasini ko'rish", "Посмотреть все"], ["Ko'p mutolaa qilingan", "Читают чаще всего"], ["Ommabop maqolalar", "Популярные статьи"], ["Mavzular xaritasi", "Обзор тем"],
        ["Kategoriyalar", "Категории"], ["Hamjamiyat", "Сообщество"], ["So'nggi tadbirlar", "Ближайшие события"], ["Barcha tadbirlar", "Все события"], ["Mavzular bo'yicha teglar", "Теги по темам"],
        ["Iqtisodiy fikrlashni rivojlantiring.", "Развивайте экономическое мышление."], ["Har bir maqola yangi tushuncha, har bir tahlil esa dunyoga boshqacha qarash imkoniyatidir.", "Каждая статья знакомит с новой идеей, а каждый анализ помогает взглянуть на мир иначе."], ["O'qishni boshlash", "Начать читать"],
        ["Hozircha maqolalar mavjud emas.", "Пока нет статей."], ["Yangi maqolalar tez orada joylanadi.", "Новые статьи появятся в ближайшее время."], ["Hozircha kategoriyalar mavjud emas.", "Пока нет категорий."],
        ["Hozircha rejalashtirilgan tadbirlar yo'q.", "Пока нет запланированных событий."], ["Teglar hozircha mavjud emas.", "Пока нет тегов."], ["ko'rish", "просмотров"],
        ["Iqtisodiyotni sinab ko'ring.", "Изучайте экономику на практике."], ["BILIMNI AMALDA QO'LLANG", "ПРИМЕНЯЙТЕ ЗНАНИЯ"], ["Mablag'ni hisoblang, bilimingizni tekshiring va iqtisodiy atamalarni sodda misollar bilan o'rganing.", "Считайте, проверяйте знания и изучайте экономические термины на простых примерах."],
        ["HISOB-KITOB", "РАСЧЁТЫ"], ["Iqtisodiy kalkulyatorlar", "Финансовые калькуляторы"], ["Kredit to'lovi, jamg'arma o'sishi, inflyatsiya va oilaviy budjetni taxminiy hisoblang.", "Рассчитайте платёж по кредиту, накопления, инфляцию и семейный бюджет."], ["Kalkulyatorlarni ochish", "Открыть калькуляторы"],
        ["5 TA SAVOL", "5 ВОПРОСОВ"], ["Mini-testlar", "Мини-тесты"], ["Iqtisodiyot, moliya yoki biznes bo'yicha savollarga javob bering va izohini o'qing.", "Ответьте на вопросы об экономике, финансах и бизнесе и прочитайте пояснения."], ["Testni boshlash", "Начать тест"],
        ["SODDA TA'RIFLAR", "ПОНЯТНЫЕ ОПРЕДЕЛЕНИЯ"], ["Bozor, pul va biznesga oid tushunchalarni qidiring, tegishli so'zlar bilan bog'lang.", "Ищите понятия о рынке, деньгах и бизнесе и изучайте связанные термины."], ["Lug'atni ko'rish", "Открыть словарь"],
        ["RASMIY MANBALAR", "ОФИЦИАЛЬНЫЕ ИСТОЧНИКИ"], ["Iqtisodiy ko'rsatkichlar", "Экономические показатели"], ["Markaziy bank kurslarini ko'ring, valyutani so'mga yoki boshqa kursga aylantiring va rasmiy statistikani toping.", "Смотрите курсы Центрального банка, конвертируйте валюту и находите официальную статистику."], ["Ko'rsatkichlarni ochish", "Открыть показатели"],
        ["BOSHLASH UCHUN", "НАЧНИТЕ ЗДЕСЬ"], ["Pulni boshqarish yo'li", "Как управлять деньгами"], ["Budjet tuzish, jamg'arish, kreditni solishtirish va raqamli xavfsizlik bo'yicha qisqa qo'llanmalar.", "Краткие рекомендации по бюджету, сбережениям, сравнению кредитов и цифровой безопасности."], ["Qo'llanmalarni ochish", "Открыть рекомендации"],
        ["O'rganish usuli:", "Как учиться:"], ["kalkulyatordagi sonlarni o'zgartirib ko'ring, so'ng mavzuga oid testni bajaring.", "измените значения в калькуляторе, затем пройдите тест по теме."],
        ["Qiymatlarni o'zgartirib, natijaga qaysi omillar ta'sir qilishini ko'ring.", "Меняйте значения и смотрите, как они влияют на результат."], ["HISOB-KITOBNI TUSHUNING", "РАЗБЕРИТЕСЬ В РАСЧЁТАХ"], ["Iqtisodiy kalkulyatorlar.", "Финансовые калькуляторы."], ["Oilaviy moliya va kichik biznesdagi rejalaringizni taxminiy hisoblang.", "Оцените семейный бюджет и планы малого бизнеса."],
        ["JAMG'ARMA", "СБЕРЕЖЕНИЯ"], ["Jamg'arma qancha bo'ladi?", "Сколько накопится?"], ["Boshlang'ich pul, har oylik qo'shimcha va taxminiy yillik foizni kiriting.", "Введите начальную сумму, ежемесячные взносы и примерную годовую ставку."],
        ["Boshlang'ich summa, so'm", "Начальная сумма, сум"], ["Har oy qo'shiladigan summa, so'm", "Ежемесячное пополнение, сум"], ["Yillik foiz, %", "Годовая ставка, %"], ["Muddat, yil", "Срок, лет"], ["Hisoblash", "Рассчитать"],
        ["Oylik qo'shimcha har oy oxirida kiritiladi, foiz esa oyma-oy hisoblanadi.", "Взносы добавляются в конце месяца, проценты начисляются ежемесячно."],
        ["KREDIT", "КРЕДИТ"], ["Taxminiy oylik to'lov", "Примерный ежемесячный платёж"], ["Annuitet usulidagi hisob. Bank komissiyasi, sug'urta va alohida shartlar kiritilmagan.", "Расчёт аннуитетным способом. Комиссии банка, страховка и особые условия не учтены."], ["Kredit summasi, so'm", "Сумма кредита, сум"], ["Muddat, oy", "Срок, месяцев"],
        ["Bu ta'limiy taxmin. Haqiqiy to'lovni bank shartnomasi belgilaydi.", "Это учебная оценка. Фактический платёж определяется договором с банком."],
        ["INFLYATSIYA", "ИНФЛЯЦИЯ"], ["Pulning xarid quvvati", "Покупательная способность"], ["Narxlar ko'tarilsa, bugungi pul miqdorining kelajakdagi xarid quvvati qanday bo'lishini ko'ring.", "Посмотрите, как рост цен может повлиять на покупательную способность сегодняшних денег."], ["Bugungi summa, so'm", "Сумма сегодня, сум"], ["Yillik inflyatsiya, %", "Годовая инфляция, %"], ["Davr, yil", "Период, лет"],
        ["Inflyatsiya foizi o'zgarmas deb olingan soddalashtirilgan hisob.", "Упрощённый расчёт с неизменным уровнем инфляции."],
        ["OILAVIY BUDJET", "СЕМЕЙНЫЙ БЮДЖЕТ"], ["Daromadni taqsimlang", "Распределите доход"], ["Foizlarni kiriting. Uch bo'lim yig'indisi 100% bo'lishi kerak.", "Укажите доли. В сумме три категории должны составлять 100%."], ["Oylik daromad, so'm", "Ежемесячный доход, сум"], ["Zarur, %", "Необходимое, %"], ["Xohish, %", "Желания, %"], ["Jamg'arma, %", "Сбережения, %"], ["Zarur xarajatlar", "Необходимые расходы"], ["Boshqa xarajatlar", "Другие расходы"], ["Jamg'arma", "Сбережения"], ["50/30/20 — faqat namunaviy taqsimot. O'z ehtiyojingizga moslang.", "Правило 50/30/20 — лишь пример. Подстройте его под свои нужды."],
        ["MAQSADLI JAMG'ARMA", "ЦЕЛЕВЫЕ НАКОПЛЕНИЯ"], ["Maqsadga qancha vaqtda yetaman?", "Когда я достигну цели?"], ["Maqsad summasi, yig'ilgan pul va oyma-oy ajratadigan mablag'ni kiriting.", "Введите сумму цели, текущие накопления и ежемесячный взнос."], ["Maqsad summasi, so'm", "Сумма цели, сум"], ["Yig'ilgan pul, so'm", "Уже накоплено, сум"], ["Har oy ajratiladigan pul", "Ежемесячный взнос"], ["Taxminiy yillik foiz, % (ixtiyoriy)", "Примерная годовая ставка, % (необязательно)"], ["Muddatni hisoblash", "Рассчитать срок"],
        ["Oylik qo'shimcha oy oxirida kiritiladi. Foiz o'zgarmaydi deb olingan taxmin; haqiqiy omonat shartlari boshqacha bo'lishi mumkin.", "Взнос добавляется в конце месяца. Ставка считается постоянной; реальные условия вклада могут отличаться."],
        ["QARZ YUKI", "ДОЛГОВАЯ НАГРУЗКА"], ["Kredit to'lovlari daromadning qancha qismini oladi?", "Какая часть дохода уходит на кредиты?"], ["Mavjud va rejalashtirilgan oylik kredit to'lovlarini birgalikda ko'ring.", "Оцените текущие и планируемые ежемесячные платежи вместе."], ["Oylik qo'lga tegadigan daromad, so'm", "Ежемесячный доход на руки, сум"], ["Hozirgi oylik qarz to'lovlari, so'm", "Текущие ежемесячные платежи по долгам, сум"], ["Yangi kreditning taxminiy oylik to'lovi, so'm", "Примерный платёж по новому кредиту, сум"], ["Yukni hisoblash", "Рассчитать нагрузку"], ["Bu faqat nisbatni ko'rsatadi; hamma uchun bir xil xavfsiz foiz chegarasi yo'q. Bank qarori va oilaviy xarajatlar alohida baholanadi.", "Это только соотношение; единого безопасного процента для всех нет. Банк и семейный бюджет оцениваются отдельно."],
        ["KICHIK BIZNES", "МАЛЫЙ БИЗНЕС"], ["Zararsizlik nuqtasi", "Точка безубыточности"], ["Oylik doimiy xarajatlarni qoplash uchun mahsulotdan nechta sotish kerakligini taxmin qiling.", "Оцените, сколько единиц нужно продать, чтобы покрыть постоянные расходы за месяц."], ["Bir dona sotuv narxi, so'm", "Цена продажи за единицу, сум"], ["Bir dona o'zgaruvchan xarajat, so'm", "Переменные расходы на единицу, сум"], ["Oylik doimiy xarajatlar, so'm", "Ежемесячные постоянные расходы, сум"], ["Rejadagi sotuv, dona", "План продаж, единиц"], ["Maqsadli foyda, so'm", "Целевая прибыль, сум"], ["Soddalashtirilgan hisob: soliq, chegirma, foiz va mavsumiy o'zgarishlar kiritilmagan.", "Упрощённый расчёт: налоги, скидки, проценты и сезонные изменения не учтены."],
        ["AYLANMA MABLAG'", "ОБОРОТНЫЕ СРЕДСТВА"], ["Oylik pul oqimi rejasi", "План денежных потоков на месяц"], ["Kutilayotgan tushum va to'lovlardan keyin biznesda qancha pul qolishini ko'ring.", "Оцените остаток средств бизнеса после ожидаемых поступлений и платежей."], ["Oy boshidagi pul qoldig'i, so'm", "Остаток денег на начало месяца, сум"], ["Oy davomida kutilayotgan tushum, so'm", "Ожидаемые поступления за месяц, сум"], ["Tovar va xomashyo, so'm", "Товары и сырьё, сум"], ["Ish haqi, so'm", "Зарплата, сум"], ["Ijara va boshqa to'lovlar, so'm", "Аренда и другие платежи, сум"], ["Qarz va soliq to'lovlari, so'm", "Платежи по долгам и налогам, сум"], ["Oyni rejalash", "Спланировать месяц"], ["Bu pul oqimi taxmini, foyda yoki buxgalteriya hisobi emas. Haqiqiy tushum va to'lov sanalari farq qilishi mumkin.", "Это оценка движения денег, а не прибыли или бухгалтерский отчёт. Фактические даты поступлений и платежей могут отличаться."],
        ["Yakuniy summa", "Итоговая сумма"], ["Kiritilgan jami pul", "Всего внесено"], ["Hisoblangan o'sish", "Расчётный прирост"], ["Taxminiy oylik to'lov", "Примерный ежемесячный платёж"], ["Jami to'lov", "Общая сумма выплат"], ["Jami foiz", "Всего процентов"], ["Kelajakdagi xarid quvvati", "Покупательная способность в будущем"], ["Shu xarid quvvatini saqlash uchun kerak bo'ladigan summa", "Сумма, необходимая для сохранения покупательной способности"], ["Maqsad summasi allaqachon yig'ilgan puldan oshmaydi.", "Накопления уже достигли или превысили цель."],
        ["Rejalash", "Планирование"], ["Boshlash uchun", "Начните здесь"], ["Pulni boshqarish yo'li.", "Как управлять деньгами."], ["KUNDALIK MOLIYAVIY KO'NIKMALAR", "ЕЖЕДНЕВНЫЕ ФИНАНСОВЫЕ НАВЫКИ"], ["Qisqa amaliy qadamlar bilan daromad va xarajatni rejalang, maqsadli jamg'aring, kredit shartlarini solishtiring va raqamli firibgarlikdan ehtiyot bo'ling.", "Планируйте доходы и расходы, копите на цели, сравнивайте условия кредитов и остерегайтесь цифрового мошенничества."],
        ["01 · REJALASH", "01 · ПЛАНИРОВАНИЕ"], ["Budjetni sodda boshlang", "Начните с простого бюджета"], ["Budjet — daromad va xarajatlarni oldindan ko'rib, maqsadlar uchun pul ajratish usuli.", "Бюджет помогает заранее оценить доходы и расходы и выделить деньги на цели."], ["Bir oyda keladigan daromad manbalarini yozing.", "Запишите источники ежемесячного дохода."], ["Majburiy xarajatlarni kundalik xarajatlardan ajrating.", "Отделите обязательные платежи от повседневных расходов."], ["Jamg'arma yoki muhim maqsad uchun qancha ajratishingizni belgilang.", "Определите сумму для накоплений или важной цели."], ["Oy oxirida reja bilan haqiqiy xarajatni solishtirib, keyingi oyga moslang.", "В конце месяца сравните план с фактическими расходами и скорректируйте следующий месяц."], ["Budjet kalkulyatorini ochish", "Открыть калькулятор бюджета"],
        ["02 · JAMG'ARMA", "02 · НАКОПЛЕНИЯ"], ["Maqsadni summaga va muddatga aylantiring", "Определите сумму и срок цели"], ["Masalan, o'qish, zarur xarid yoki kutilmagan xarajat uchun kerakli summa va taxminiy muddatni belgilang.", "Укажите сумму и примерный срок цели — например, на образование, важную покупку или непредвиденные расходы."], ["Maqsad summasidan allaqachon yig'ilgan pulni ayiring.", "Вычтите накопленное из суммы цели."], ["Qolgan summani oylar soniga bo'lib, boshlang'ich oylik maqsadni toping.", "Разделите остаток на число месяцев, чтобы определить начальный ежемесячный взнос."], ["Daromad o'zgarsa, planni qayta hisoblang; kichik va muntazam qadam ham foydali.", "Пересчитывайте план при изменении дохода; небольшие регулярные шаги тоже помогают."], ["Jamg'arma maqsadini hisoblash", "Рассчитать накопления на цель"],
        ["03 · KREDIT", "03 · КРЕДИТЫ"], ["Faqat oylik to'lovni emas, jami narxni solishtiring", "Сравнивайте полную стоимость, а не только ежемесячный платёж"], ["Kredit takliflarini ko'rganda foiz, muddat, komissiya, jami qaytariladigan summa va kechikish shartlarini birgalikda o'qing.", "Сравнивая кредиты, изучите ставку, срок, комиссии, общую сумму возврата и условия просрочки."], ["Oylik to'lovni hozirgi daromad va boshqa qarz to'lovlari bilan birga hisoblang.", "Оцените платёж с учётом дохода и других долгов."], ["Shartnoma va to'lov jadvalidagi jami summani tekshiring.", "Проверьте общую сумму в договоре и графике платежей."], ["Shoshiltirish yoki tushunarsiz shart bo'lsa, hujjatni o'qib chiqish uchun vaqt oling.", "Если вас торопят или условие непонятно, найдите время внимательно прочитать документы."], ["Qarz yukini hisoblash", "Рассчитать долговую нагрузку"],
        ["04 · KICHIK BIZNES", "04 · МАЛЫЙ БИЗНЕС"], ["Pul oqimi va biznes hisobini tartibga soling", "Ведите учёт бизнеса и денежных потоков"], ["Sotuv tushumi foyda bilan bir xil emas. Xarajat va tushum sanalarini kuzatish aylanma mablag' qachon yetishmasligini oldindan ko'rsatishi mumkin.", "Выручка от продаж — не то же самое, что прибыль. Учёт дат поступлений и платежей помогает заранее заметить нехватку оборотных средств."], ["Shaxsiy pul va biznes pulini alohida hisobda yuriting.", "Ведите личные и бизнес-средства раздельно."], ["Har kuni tushum, tovar/xomashyo, ish haqi va boshqa to'lovlarni qayd qiling.", "Ежедневно записывайте поступления, закупки, зарплату и другие платежи."], ["Oylik daromad rejasidan tashqari to'lovlar qaysi kuni kelishini ham yozing.", "Записывайте даты платежей, а не только месячные суммы."], ["Bir dona mahsulotdan o'zgaruvchan xarajatlarni ayirib, doimiy xarajatni qoplash uchun kerakli sotuvni hisoblang.", "Вычтите переменные расходы на единицу из её цены и оцените продажи для покрытия постоянных расходов."], ["Zararsizlik nuqtasini hisoblash", "Рассчитать точку безубыточности"], ["Oylik pul oqimini rejalash", "Планировать денежный поток"],
        ["05 · RAQAMLI XAVFSIZLIK", "05 · ЦИФРОВАЯ БЕЗОПАСНОСТЬ"], ["Kod, parol va karta ma'lumotlarini himoya qiling", "Защитите коды, пароли и данные карты"], ["Notanish qo'ng'iroq, “mukofot”, yordam puli yoki shoshilinch “hisobingiz xavfda” xabari ehtiyotkorlik talab qiladi.", "Будьте осторожны с неожиданными звонками, обещаниями призов и срочными сообщениями об опасности для счёта."], ["SMS tasdiqlash kodi, PIN, CVV va ilova parolini hech kimga aytmang.", "Никому не сообщайте SMS-коды, PIN, CVV и пароль приложения."], ["Xabardagi shubhali havolani ochmang; tashkilotga uning rasmiy sayti yoki ilovasidagi aloqa orqali o'zingiz bog'laning.", "Не открывайте подозрительные ссылки. Свяжитесь с организацией через её официальный сайт или приложение."], ["Notanish odam yuborgan ilovani o'rnatmang va pulni “xavfsiz hisob”ga o'tkazmang.", "Не устанавливайте приложения от незнакомцев и не переводите деньги на так называемый «безопасный счёт»."], ["Ma'lumotni aytib yuborgan bo'lsangiz, bankning rasmiy kanali orqali darhol murojaat qilib, kartani yoki kirishni bloklashni so'rang.", "Если вы сообщили данные, сразу обратитесь в банк по официальному каналу и узнайте, как защитить карту или доступ."], ["Xavfsizlik bo'yicha mini-testni yechish", "Пройти тест по безопасности"],
        ["Eslatma:", "Примечание:"], ["bu materiallar umumiy ta'lim uchun. Bank mahsulotlarining shartlari farq qiladi; qaror qilishdan oldin rasmiy shartlarni o'qing. Kalkulyator natijalari taxminiy va hech qanday daromad yoki kredit tasdig'ini kafolatlamaydi.", "Материалы предназначены для общего обучения. Условия банковских продуктов различаются — изучите их перед решением. Результаты калькуляторов примерные и не гарантируют доход или одобрение кредита."], ["TEKSHIRILGAN MANBALAR", "ПРОВЕРЕННЫЕ ИСТОЧНИКИ"], ["Rasmiy tavsiyalar", "Официальные рекомендации"],
        ["Valyuta kurslari", "Курсы валют"], ["SO'MGA NISBATAN", "К УЗБЕКСКОМУ СУМУ"], ["Kurs sanasi:", "Дата курса:"], ["uchun rasmiy kurs", "официальный курс"], ["Valyutani hisoblang", "Конвертер валют"], ["Miqdor", "Сумма"], ["Qaysi valyutadan", "Из валюты"], ["Qaysi valyutaga", "В валюту"], ["Almashtirish", "Поменять местами"], ["Markaziy bank sahifasida ko'ring", "На сайте Центрального банка"], ["Rasmiy kurs hisob-kitob va hisobotlar uchun belgilanadi; banklarning valyuta sotib olish yoki sotish narxi bundan farq qilishi mumkin.", "Официальный курс установлен для расчётов и отчётности; курсы покупки и продажи в банках могут отличаться."], ["Natija", "Результат"], ["Yana kuzatish mumkin", "Другие показатели"], ["Asosiy stavka", "Основная ставка"], ["Inflyatsiya va narxlar", "Инфляция и цены"], ["Rasmiy sahifani ochish", "Открыть официальный сайт"], ["Rasmiy statistikani ochish", "Открыть официальную статистику"], ["Kurslarni hozir olib bo'lmadi.", "Не удалось загрузить курсы валют."],
        ["Mavzu", "Тема"], ["Aralash mavzular", "Смешанные темы"], ["Iqtisodiyot", "Экономика"], ["Moliya", "Финансы"], ["Biznes", "Бизнес"], ["Raqamli xavfsizlik", "Цифровая безопасность"], ["Savol", "Вопрос"], ["Keyingi savol", "Следующий вопрос"], ["Natijani ko'rish", "Посмотреть результат"], ["TEST YAKUNLANDI", "ТЕСТ ЗАВЕРШЁН"], ["Yana bir test", "Ещё один тест"], ["Savollar umumiy tushunchalarni o'rganish uchun tuzilgan.", "Вопросы предназначены для изучения общих понятий."], ["Javob variantlari", "Варианты ответов"],
        ["Qidirish", "Поиск"], ["Qidirish...", "Поиск..."], ["Atama yoki ta'rif bo'yicha qidiring", "Поиск по термину или определению"], ["Barcha bo'limlar", "Все разделы"], ["Atamalar", "Термины"], ["Natijalar", "Результаты"], ["Hech narsa topilmadi.", "Ничего не найдено."], ["Valyuta kursi", "Обменный курс"], ["Xarid quvvati", "Покупательная способность"], ["Pul oqimi", "Денежный поток"], ["Zararsizlik nuqtasi", "Точка безубыточности"], ["Aylanma mablag'", "Оборотные средства"],
        ["Maqolalar topilmadi.", "Статьи не найдены."], ["Natijalar topilmadi.", "Результаты не найдены."], ["Maqolalarni qidirish", "Поиск статей"], ["Barcha mavzular", "Все темы"], ["Saralash", "Сортировка"], ["Eng yangi", "Сначала новые"], ["Eng ko'p o'qilgan", "Сначала популярные"], ["Batafsil", "Подробнее"], ["Oldingi", "Назад"], ["Keyingi", "Далее"], ["Sahifa", "Страница"], ["Tadbir topilmadi.", "События не найдены."], ["Hozircha tadbirlar mavjud emas.", "Пока нет событий."],
        ["Biz bilan bog'laning", "Свяжитесь с нами"], ["Savol, taklif yoki hamkorlik bo'yicha yozing - imkon qadar tez javob beramiz", "Напишите нам с вопросом, предложением или по поводу сотрудничества. Мы ответим как можно скорее."], ["Aloqa ma'lumotlari", "Контактная информация"], ["Xabar yuborish", "Отправить сообщение"], ["Xabarni yuborish", "Отправить сообщение"], ["1 ish kuni", "1 рабочий день"], ["ichida javob beramiz - dam olish kunlari hisobga kirmaydi", "— обычный срок ответа, выходные не учитываются."], ["Ism", "Имя"], ["To'liq ism", "Полное имя"], ["Elektron pochta", "Электронная почта"], ["Telefon", "Телефон"], ["Xabar", "Сообщение"], ["Mavzu", "Тема"],
        ["Xush kelibsiz", "Добро пожаловать"], ["Hisobingizga kirib, iqtisodiy bilimlarni o'rganishni davom ettiring", "Войдите, чтобы продолжить изучать экономику."], ["Parol", "Пароль"], ["Parolni ko'rsatish/yashirish", "Показать или скрыть пароль"], ["Hisobingiz yo'qmi?", "Нет аккаунта?"],
        ["Sodda tushuntirish", "Понятные объяснения"], ["Amaliy foyda", "Практическая польза"], ["Ishonch", "Доверие"], ["Tamoyillar", "Принципы"], ["Ish tamoyillarimiz", "Наши принципы"], ["Faktlarga asoslangan kontent", "Материалы на основе фактов"], ["Doimiy o'sish", "Постоянное развитие"], ["Ochiqlik", "Открытость"],
        ["Asosiy stavka", "Основная ставка"], ["Tannarx", "Себестоимость"], ["Foyda", "Прибыль"], ["Daromad", "Доход"], ["Xarajat", "Расход"], ["Kredit", "Кредит"], ["Inflyatsiya", "Инфляция"], ["Jamg'arma", "Накопления"],
        ["Interfeys tarjima qilingan. Maqola, tadbir va ayrim o'quv materiallari o'zbek tilida qolishi mumkin.", "Интерфейс переведён. Исходные статьи, объявления о событиях и некоторые учебные материалы могут быть на узбекском языке."],
    ];

    function normalize(value) {
        return value.normalize("NFC").trim().replace(/[’‘ʻʼ`]/g, "'").replace(/\s+/g, " ");
    }

    const catalogs = Object.fromEntries([["en", englishPairs], ["ru", russianPairs]].map(([locale, pairs]) => [
        locale,
        new Map(pairs.map(([source, target]) => [normalize(source), target])),
    ]));

    const nodeState = new WeakMap();
    const attributeState = new WeakMap();
    const observedAttributes = ["aria-label", "title", "placeholder", "alt", "value", "content"];
    const localeTags = { uz: "uz-Latn", "uz-alt": "uz-Latn-x-alt", en: "en", ru: "ru" };

    function newUzbekText(value) {
        const swapDigraph = (match) => match === match.toUpperCase() || match[0] === match[0].toUpperCase() ? "Ş" : "ş";
        return value
            .replace(/([oOgG])['’‘ʻʼ`]/g, (_, letter) => {
                const upper = letter === letter.toUpperCase();
                const isO = letter.toLowerCase() === "o";
                return upper ? (isO ? "Ö" : "Ğ") : (isO ? "ö" : "ğ");
            })
            .replace(/sh/gi, swapDigraph);
    }

    function translateSegment(source, language) {
        if (language === "uz-alt") return newUzbekText(source);
        const catalog = catalogs[language];
        if (!catalog) return source;
        const direct = catalog.get(normalize(source));
        if (direct !== undefined) return direct;
        const dynamic = normalize(source);
        const rules = language === "en" ? [
            [/^(\d+) oy$/, (_, n) => `${n} months`], [/^(\d+) yil$/, (_, n) => `${n} years`],
            [/^(\d+) dona$/, (_, n) => `${n} units`], [/^(\d+) ko'rish$/, (_, n) => `${n} views`],
            [/^Taxminiy yakuniy summa: (.+)$/, (_, value) => `Estimated final amount: ${value.replace(/ so'm/g, " UZS")}`],
            [/^Kiritilgan jami pul: (.+)$/, (_, value) => `Total contributed: ${value.replace(/ so'm/g, " UZS")}`],
            [/^Hisoblangan o'sish: (.+)$/, (_, value) => `Estimated growth: ${value.replace(/ so'm/g, " UZS")}`],
            [/^Taxminiy oylik to'lov: (.+)$/, (_, value) => `Estimated monthly payment: ${value.replace(/ so'm/g, " UZS")}`],
            [/^Jami to'lov: (.+)$/, (_, value) => `Total payments: ${value.replace(/ so'm/g, " UZS")}`],
            [/^Jami foiz: (.+)$/, (_, value) => `Total interest: ${value.replace(/ so'm/g, " UZS")}`],
            [/^Zarur xarajatlar \((.+)\): (.+)$/, (_, percent, value) => `Needs (${percent}): ${value.replace(/ so'm/g, " UZS")}`],
            [/^Boshqa xarajatlar \((.+)\): (.+)$/, (_, percent, value) => `Wants (${percent}): ${value.replace(/ so'm/g, " UZS")}`],
            [/^Jamg'arma \((.+)\): (.+)$/, (_, percent, value) => `Savings (${percent}): ${value.replace(/ so'm/g, " UZS")}`],
            [/^Taxminiy muddat: (.+) \((.+) oy\)$/, (_, duration, months) => `Estimated time: ${duration} (${months} months)`],
            [/^Shu vaqt ichida kiritilgan pul: (.+)$/, (_, value) => `Total contributed during this time: ${value.replace(/ so'm/g, " UZS")}`],
            [/^Hozirgi to'lovlar daromadning (.+)% ini tashkil qiladi\.$/, (_, value) => `Current payments are ${value}% of income.`],
            [/^Yangi to'lov bilan jami: (.+) \((.+)%\)\.$/, (_, amount, percent) => `With the new payment: ${amount.replace(/ so'm/g, " UZS")} (${percent}%).`],
            [/^To'lovlardan keyin qoladigan daromad: (.+)\.$/, (_, value) => `Income remaining after payments: ${value.replace(/ so'm/g, " UZS")}.`],
            [/^Bir donadan doimiy xarajatlarni qoplashga qoladi: (.+) \((.+)%\)\.$/, (_, amount, percent) => `Contribution per unit toward fixed costs: ${amount.replace(/ so'm/g, " UZS")} (${percent}%).`],
            [/^Zararsizlik uchun: (.+) dona \(taxminiy tushum (.+)\)\.$/, (_, units, value) => `Break-even sales: ${units} units (estimated revenue ${value.replace(/ so'm/g, " UZS")}).`],
            [/^Rejadagi (.+) donada taxminiy natija: (.+)\.$/, (_, units, value) => `Estimated result at ${units} planned units: ${value.replace(/ so'm/g, " UZS")}.`],
            [/^(.+) maqsadli foyda uchun: (.+) dona\.$/, (_, profit, units) => `Units needed for a target profit of ${profit.replace(/ so'm/g, " UZS")}: ${units}.`],
            [/^Kutilayotgan jami to'lovlar: (.+)\.$/, (_, value) => `Expected total payments: ${value.replace(/ so'm/g, " UZS")}.`],
            [/^Oyning sof pul oqimi: (.+)\.$/, (_, value) => `Net cash flow for the month: ${value.replace(/ so'm/g, " UZS")}.`],
            [/^Oy oxiridagi taxminiy qoldiq: (.+)\.$/, (_, value) => `Estimated closing balance: ${value.replace(/ so'm/g, " UZS")}.`],
            [/^Reja bo'yicha (.+) yetishmaydi\. Tushum va to'lov muddatlarini qayta ko'rib chiqing\.$/, (_, value) => `The plan is short by ${value.replace(/ so'm/g, " UZS")}. Review the timing of receipts and payments.`],
            [/^(\d+)\/(\d+) ta to'g'ri javob$/, (_, score, total) => `${score} of ${total} correct`],
            [/^To'g'ri\. (.+)$/, (_, explanation) => `Correct. ${explanation}`],
            [/^To'g'ri javob: (.+)\. (.+)$/, (_, answer, explanation) => `Correct answer: ${answer}. ${explanation}`],
        ] : [
            [/^(\d+) oy$/, (_, n) => `${n} мес.`], [/^(\d+) yil$/, (_, n) => `${n} лет`],
            [/^(\d+) dona$/, (_, n) => `${n} шт.`], [/^(\d+) ko'rish$/, (_, n) => `${n} просмотров`],
            [/^Taxminiy yakuniy summa: (.+)$/, (_, value) => `Примерная итоговая сумма: ${value.replace(/ so'm/g, " сум")}`],
            [/^Kiritilgan jami pul: (.+)$/, (_, value) => `Всего внесено: ${value.replace(/ so'm/g, " сум")}`],
            [/^Hisoblangan o'sish: (.+)$/, (_, value) => `Расчётный прирост: ${value.replace(/ so'm/g, " сум")}`],
            [/^Taxminiy oylik to'lov: (.+)$/, (_, value) => `Примерный ежемесячный платёж: ${value.replace(/ so'm/g, " сум")}`],
            [/^Jami to'lov: (.+)$/, (_, value) => `Общая сумма выплат: ${value.replace(/ so'm/g, " сум")}`],
            [/^Jami foiz: (.+)$/, (_, value) => `Всего процентов: ${value.replace(/ so'm/g, " сум")}`],
            [/^Zarur xarajatlar \((.+)\): (.+)$/, (_, percent, value) => `Необходимые расходы (${percent}): ${value.replace(/ so'm/g, " сум")}`],
            [/^Boshqa xarajatlar \((.+)\): (.+)$/, (_, percent, value) => `Другие расходы (${percent}): ${value.replace(/ so'm/g, " сум")}`],
            [/^Jamg'arma \((.+)\): (.+)$/, (_, percent, value) => `Сбережения (${percent}): ${value.replace(/ so'm/g, " сум")}`],
            [/^Taxminiy muddat: (.+) \((.+) oy\)$/, (_, duration, months) => `Примерный срок: ${duration} (${months} мес.)`],
            [/^Shu vaqt ichida kiritilgan pul: (.+)$/, (_, value) => `Всего внесено за этот период: ${value.replace(/ so'm/g, " сум")}`],
            [/^Hozirgi to'lovlar daromadning (.+)% ini tashkil qiladi\.$/, (_, value) => `Текущие платежи составляют ${value}% дохода.`],
            [/^Yangi to'lov bilan jami: (.+) \((.+)%\)\.$/, (_, amount, percent) => `С новым платежом: ${amount.replace(/ so'm/g, " сум")} (${percent}%).`],
            [/^To'lovlardan keyin qoladigan daromad: (.+)\.$/, (_, value) => `Остаток дохода после платежей: ${value.replace(/ so'm/g, " сум")}.`],
            [/^Bir donadan doimiy xarajatlarni qoplashga qoladi: (.+) \((.+)%\)\.$/, (_, amount, percent) => `Вклад с единицы товара в покрытие постоянных затрат: ${amount.replace(/ so'm/g, " сум")} (${percent}%).`],
            [/^Zararsizlik uchun: (.+) dona \(taxminiy tushum (.+)\)\.$/, (_, units, value) => `Продажи для безубыточности: ${units} шт. (примерная выручка ${value.replace(/ so'm/g, " сум")}).`],
            [/^Rejadagi (.+) donada taxminiy natija: (.+)\.$/, (_, units, value) => `Ожидаемый результат при продаже ${units} шт.: ${value.replace(/ so'm/g, " сум")}.`],
            [/^(.+) maqsadli foyda uchun: (.+) dona\.$/, (_, profit, units) => `Продажи для целевой прибыли ${profit.replace(/ so'm/g, " сум")}: ${units} шт.`],
            [/^Kutilayotgan jami to'lovlar: (.+)\.$/, (_, value) => `Ожидаемые платежи всего: ${value.replace(/ so'm/g, " сум")}.`],
            [/^Oyning sof pul oqimi: (.+)\.$/, (_, value) => `Чистый денежный поток за месяц: ${value.replace(/ so'm/g, " сум")}.`],
            [/^Oy oxiridagi taxminiy qoldiq: (.+)\.$/, (_, value) => `Примерный остаток на конец месяца: ${value.replace(/ so'm/g, " сум")}.`],
            [/^Reja bo'yicha (.+) yetishmaydi\. Tushum va to'lov muddatlarini qayta ko'rib chiqing\.$/, (_, value) => `По плану не хватает ${value.replace(/ so'm/g, " сум")}. Проверьте даты поступлений и платежей.`],
            [/^(\d+)\/(\d+) ta to'g'ri javob$/, (_, score, total) => `Правильных ответов: ${score} из ${total}`],
            [/^To'g'ri\. (.+)$/, (_, explanation) => `Верно. ${explanation}`],
            [/^To'g'ri javob: (.+)\. (.+)$/, (_, answer, explanation) => `Правильный ответ: ${answer}. ${explanation}`],
        ];
        for (const [pattern, render] of rules) {
            const match = dynamic.match(pattern);
            if (match) return render(...match);
        }
        return source;
    }

    function localizeValue(source, language) {
        return source.split("\n").map((line) => {
            const leading = line.match(/^\s*/)?.[0] || "";
            const trailing = line.match(/\s*$/)?.[0] || "";
            const core = line.slice(leading.length, line.length - trailing.length || undefined);
            return core ? leading + translateSegment(core, language) + trailing : line;
        }).join("\n");
    }

    function localizeTextNode(node, language) {
        const current = node.nodeValue;
        let state = nodeState.get(node);
        if (!state || current !== state.rendered) state = { source: current, rendered: current };
        const next = localizeValue(state.source, language);
        if (next !== current) node.nodeValue = next;
        nodeState.set(node, { source: state.source, rendered: next });
    }

    function shouldSkip(element) {
        return !element || element.closest("script,style,noscript,code,pre,textarea,[data-no-translate],svg,#languageMenu");
    }

    function localizeAttributes(root, language) {
        const elements = [];
        if (root.nodeType === Node.ELEMENT_NODE) elements.push(root);
        if (root.querySelectorAll) elements.push(...root.querySelectorAll("*"));
        elements.forEach((element) => {
            if (shouldSkip(element)) return;
            const state = attributeState.get(element) || new Map();
            observedAttributes.forEach((name) => {
                if (!element.hasAttribute(name)) return;
                if (name === "value" && !/^(button|submit)$/i.test(element.type || "")) return;
                const current = element.getAttribute(name);
                let record = state.get(name);
                if (!record || current !== record.rendered) record = { source: current, rendered: current };
                const next = localizeValue(record.source, language);
                if (next !== current) element.setAttribute(name, next);
                state.set(name, { source: record.source, rendered: next });
            });
            attributeState.set(element, state);
        });
    }

    function localizeTree(root, language) {
        if (!root) return;
        if (root.nodeType === Node.TEXT_NODE) {
            if (!shouldSkip(root.parentElement)) localizeTextNode(root, language);
            return;
        }
        localizeAttributes(root, language);
        const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        let node;
        while ((node = walker.nextNode())) {
            if (!shouldSkip(node.parentElement)) localizeTextNode(node, language);
        }
    }

    function applyTheme(theme) {
        document.documentElement.dataset.theme = theme;
        const toLight = theme === "dark";
        const language = currentLanguage();
        const labels = {
            uz: ["Light rejimga o'tish", "Dark rejimga o'tish"],
            "uz-alt": ["Light rejimga oʻtish", "Dark rejimga oʻtish"],
            en: ["Switch to light mode", "Switch to dark mode"],
            ru: ["Включить светлую тему", "Включить тёмную тему"],
        }[language];
        const label = labels[toLight ? 0 : 1];
        themeButton.setAttribute("aria-label", label);
        themeButton.setAttribute("aria-pressed", String(theme === "light"));
        themeButton.title = label;
        const themeIcon = themeButton.querySelector("[data-theme-icon]");
        themeIcon.innerHTML = toLight
            ? '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42M2 12h2m16 0h2M4.93 19.07l1.42-1.42m11.3-11.3 1.42-1.42"/>'
            : '<path d="M20.5 14.3A8.5 8.5 0 0 1 9.7 3.5 8.5 8.5 0 1 0 20.5 14.3Z"/>';
        themeButton.querySelector("[data-theme-label]").textContent = label;
        const themeColor = document.querySelector('meta[name="theme-color"]');
        if (themeColor) themeColor.content = theme === "light" ? "#f4f6f8" : "#0B1118";
    }

    function applyLanguage(language) {
        const valid = ["uz", "uz-alt", "en", "ru"].includes(language) ? language : "uz";
        languageOptions.forEach((option) => {
            const selected = option.dataset.languageChoice === valid;
            option.setAttribute("aria-checked", String(selected));
            option.classList.toggle("is-selected", selected);
        });
        languageTrigger.querySelector("[data-current-language]").textContent = languageCodes[valid];
        languageTrigger.setAttribute("aria-label", `${languageNames[valid]} · ${languageCodes[valid]}`);
        document.documentElement.lang = localeTags[valid];
        document.documentElement.dir = "ltr";
        document.documentElement.dataset.language = valid;
        if (languageNotice) {
            const showNotice = valid === "en" || valid === "ru";
            languageNotice.hidden = !showNotice;
            languageNotice.textContent = showNotice
                ? "Ayrim sahifalar, maqola, tadbir va o'quv materiallari asl o'zbekcha matnda qolishi mumkin."
                : "";
        }
        localizeTree(document.body, valid);
        localizeTree(document.head, valid);
        const localeMeta = document.querySelector('meta[property="og:locale"]');
        if (localeMeta) localeMeta.content = valid === "en" ? "en_US" : valid === "ru" ? "ru_RU" : "uz_UZ";
        applyTheme(document.documentElement.dataset.theme || "dark");
    }

    let preferredTheme = null;
    try {
        preferredTheme = localStorage.getItem(THEME_KEY);
        const savedLanguage = localStorage.getItem(LANG_KEY) || "uz";
        applyLanguage(savedLanguage);
    } catch (_) {
        applyLanguage("uz");
    }

    themeButton.addEventListener("click", () => {
        const nextTheme = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
        try { localStorage.setItem(THEME_KEY, nextTheme); } catch (_) {}
        preferredTheme = nextTheme;
        applyTheme(nextTheme);
    });

    const systemTheme = window.matchMedia("(prefers-color-scheme: light)");
    systemTheme.addEventListener?.("change", (event) => {
        if (preferredTheme === "light" || preferredTheme === "dark") return;
        applyTheme(event.matches ? "light" : "dark");
    });

    const observer = new MutationObserver((records) => {
        const language = currentLanguage();
        records.forEach((record) => {
            if (record.type === "characterData") localizeTextNode(record.target, language);
            else if (record.type === "attributes") localizeAttributes(record.target, language);
            else record.addedNodes.forEach((node) => localizeTree(node, language));
        });
    });
    observer.observe(document.body, {
        subtree: true,
        childList: true,
        characterData: true,
        attributes: true,
        attributeFilter: observedAttributes,
    });
})();
