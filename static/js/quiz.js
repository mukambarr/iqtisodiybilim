(() => {
    const questions = [
        { topic: "economics", label: "Iqtisodiyot", question: "Inflyatsiya uzoq vaqt yuqori bo‘lsa, odatda nima yuz beradi?", options: ["Pulning xarid quvvati pasayadi", "Pulning xarid quvvati oshadi", "Barcha narxlar bir xil qoladi", "Ishlab chiqarish to‘xtaydi"], answer: 0, explanation: "Narxlar umumiy darajasi ko‘tarilganda bir xil pulga oldingidan kamroq mahsulot olish mumkin." },
        { topic: "economics", label: "Iqtisodiyot", question: "Muqobil xarajat nimani anglatadi?", options: ["Har qanday soliqni", "Tanlov sabab voz kechilgan eng yaxshi imkoniyat qiymatini", "Faqat naqd pul xarajatini", "Kelajakdagi barcha daromadni"], answer: 1, explanation: "Har bir tanlov boshqa bir imkoniyatdan voz kechishni anglatadi. Muqobil xarajat — voz kechilgan eng yaxshi variant qiymati." },
        { topic: "economics", label: "Iqtisodiyot", question: "Boshqa shartlar o‘zgarmasa, tovar narxi oshganda xaridorlar talabi ko‘pincha qanday o‘zgaradi?", options: ["Oshadi", "Kamayadi", "Doim o‘zgarmaydi", "Taklifga aylanadi"], answer: 1, explanation: "Odatda narx oshishi xarid miqdorini kamaytiradi. Daromad va boshqa shartlar ham talabga ta’sir qilishi mumkin." },
        { topic: "economics", label: "Iqtisodiyot", question: "YaIM nimani o‘lchashga yordam beradi?", options: ["Mamlakatdagi har bir kishining boyligini", "Mamlakatda davr davomida ishlab chiqarilgan yakuniy tovar va xizmatlar qiymatini", "Faqat davlat budjetini", "Faqat eksport miqdorini"], answer: 1, explanation: "YaIM mamlakat hududida davr davomida ishlab chiqarilgan yakuniy tovar va xizmatlarning umumiy bozor qiymatini ifodalaydi." },
        { topic: "finance", label: "Moliya", question: "Murakkab foizning asosiy xususiyati nima?", options: ["Foiz faqat boshidagi summadan hisoblanadi", "Hisoblangan foiz ham keyingi davrda foiz keltirishi mumkin", "Foiz doimo nol bo‘ladi", "Asosiy summa kamayadi"], answer: 1, explanation: "Foiz summaga qo‘shilgach, keyingi davrda foiz hisoblanadigan baza kattalashishi mumkin." },
        { topic: "finance", label: "Moliya", question: "Oilaviy budjet yuritishning foydasi nimada?", options: ["Daromadni cheksiz oshiradi", "Pul qayerga ketayotganini ko‘rsatib, reja tuzishga yordam beradi", "Barcha xarajatlarni bekor qiladi", "Narxlarni pasaytiradi"], answer: 1, explanation: "Budjet daromad va xarajatlarni ko‘rinadigan qiladi, shunda maqsadlar uchun pul ajratish osonlashadi." },
        { topic: "finance", label: "Moliya", question: "Valyuta kursi nimani bildiradi?", options: ["Bankdagi hisob raqamini", "Bir valyutaning boshqa valyutadagi qiymatini", "Faqat bank komissiyasini", "Davlat qarzini"], answer: 1, explanation: "Kurs, masalan, 1 AQSh dollari necha so‘mga tengligini ko‘rsatishi mumkin. Rasmiy va bankdagi oldi-sotdi kurslari farqlanishi mumkin." },
        { topic: "finance", label: "Moliya", question: "Diversifikatsiya nima uchun ishlatiladi?", options: ["Barcha pulni bitta aktivga qo‘yish uchun", "Mablag‘ni turli yo‘nalishlarga taqsimlab, bitta manbaga bog‘liqlikni kamaytirish uchun", "Kredit foizini avtomatik bekor qilish uchun", "Daromadni kafolatlash uchun"], answer: 1, explanation: "Turli yo‘nalishlarga taqsimlash bitta aktiv yoki faoliyatdagi muammoning umumiy natijaga ta’sirini kamaytirishi mumkin, lekin xavfni yo‘q qilmaydi." },
        { topic: "business", label: "Biznes", question: "Foyda qanday aniqlanadi?", options: ["Xarajat + soliq", "Daromad − xarajat", "Narx × soliq", "Daromad + qarz"], answer: 1, explanation: "Sodda hisobda foyda — daromaddan tegishli xarajatlar ayrilgandan keyin qolgan qism." },
        { topic: "business", label: "Biznes", question: "Mahsulot tannarxi nimani ko‘rsatadi?", options: ["Uni ishlab chiqarish yoki yetkazish uchun ketgan xarajatlarni", "Faqat do‘kondagi sotuv narxini", "Xaridorlar sonini", "Korxonaning barcha aktivlarini"], answer: 0, explanation: "Tannarx mahsulotni yaratish yoki xizmat ko‘rsatish uchun sarflangan resurslar qiymatini jamlaydi." },
        { topic: "business", label: "Biznes", question: "Daromad va foyda o‘rtasidagi farq qaysi?", options: ["Ular doimo bir xil", "Daromad — tushum, foyda esa xarajatlar ayrilgandan keyingi qism", "Foyda xarajatdan oldin hisoblanadi", "Daromad faqat soliqdan iborat"], answer: 1, explanation: "Tushum xarajatlarni hali ayirmaydi. Foyda xarajatlar ayrilgach aniqlanadi." },
        { topic: "business", label: "Biznes", question: "Agar bir mahsulotning narxi va sotilgan miqdori ma’lum bo‘lsa, savdo tushumini qanday topish mumkin?", options: ["Narxni miqdorga ko‘paytirib", "Narxdan miqdorni ayirib", "Miqdorni narxga bo‘lib", "Faqat xarajatni bilib"], answer: 0, explanation: "Sodda holatda tushum = bir dona narxi × sotilgan dona soni. Boshqa chegirma va qaytarishlar bu hisobni o‘zgartirishi mumkin." },
        { topic: "business", label: "Biznes", question: "Zararsizlik nuqtasida nima sodir bo‘ladi?", options: ["Tushum xarajatlarni qoplaydi", "Soliq bekor bo‘ladi", "Har bir mahsulot zarar keltiradi", "Kredit avtomatik yopiladi"], answer: 0, explanation: "Zararsizlik nuqtasida jami tushum tegishli xarajatlarni qoplaydi; bu hisob narx va xarajatlar o‘zgarmaydi degan soddalashtirilgan farazga asoslanadi." },
        { topic: "business", label: "Biznes", question: "Nega biznesning pul oqimini kuzatish kerak?", options: ["Foydani avtomatik kafolatlaydi", "Kutilayotgan tushum va to‘lovlar sabab qoldiq qachon kamayishini ko‘rsatadi", "Soliq hisobotini almashtiradi", "Mahsulot narxini belgilab beradi"], answer: 1, explanation: "Pul oqimi kassa va bank hisobiga kiradigan hamda chiqadigan pulni ko‘rsatadi. U foyda yoki buxgalteriya hisobotining o‘rnini bosmaydi." },
        { topic: "safety", label: "Raqamli xavfsizlik", question: "Bank xodimi deb qo‘ng‘iroq qilgan odam SMS tasdiqlash kodini so‘rasa nima qilasiz?", options: ["Kodini aytaman, keyin tekshiraman", "Qo‘ng‘iroqni tugatib, bankning rasmiy raqamiga o‘zim bog‘lanaman", "Kodni do‘stimga yuboraman", "Bank ilovasini o‘chiraman"], answer: 1, explanation: "Markaziy bank maxfiy kodni hech kimga bermaslikni va tashkilot bilan uning rasmiy kanali orqali bog‘lanishni tavsiya qiladi." },
        { topic: "safety", label: "Raqamli xavfsizlik", question: "Xabarda yordam puli yutganingiz aytilib, havola orqali karta ma’lumotlari va kod so‘raldi. Eng xavfsiz qadam qaysi?", options: ["Havolani ochib tekshirish", "Kodni yuborish", "Havolani ochmasdan, rasmiy manbadan taklifni tekshirish", "Xabarni yaqinlarga tarqatish"], answer: 2, explanation: "Soxta yordam va sovrin sahifalari karta ma’lumotlarini o‘g‘irlashga urinishi mumkin. Shubhali havolaga ma’lumot kiritmang." },
        { topic: "safety", label: "Raqamli xavfsizlik", question: "Siz qilmagan to‘lov uchun tasdiqlash SMS-kodi keldi. Nima qilasiz?", options: ["Kodni qo‘ng‘iroq qilgan odamga aytaman", "Bankning rasmiy ilovasi yoki sayti orqali darhol bankka murojaat qilaman", "SMSni e’tiborsiz qoldirib kodni saqlayman", "Telefonni qayta ishga tushiraman"], answer: 1, explanation: "Kodni hech kimga aytmang. Operatsiya sizniki bo‘lmasa, bankning rasmiy kanalidan foydalanib kartani yoki kirishni himoyalang." },
        { topic: "safety", label: "Raqamli xavfsizlik", question: "Notanish odam pulingizni ‘xavfsiz hisob’ga zudlik bilan o‘tkazishni buyurdi. Bu nimani anglatishi mumkin?", options: ["Bankning oddiy tekshiruvi", "Shoshiltirish orqali boshqarishga urinish; avval rasmiy bankdan tekshirish kerak", "Pulni ko‘paytirish usuli", "Kreditni yopishning yagona yo‘li"], answer: 1, explanation: "Shoshiltirish va pulni boshqa hisobga o‘tkazishni talab qilish — jiddiy ogohlantiruvchi belgi. Qo‘ng‘iroqni tugatib, bankka o‘zingiz bog‘laning." },
        { topic: "safety", label: "Raqamli xavfsizlik", question: "Kimdir messenjer orqali ‘bank xavfsizligi ilovasi’ni o‘rnatishni so‘radi. Qaysi yo‘l ma’qul?", options: ["Ilovani yuborgan odam aytganidek o‘rnatish", "Faqat rasmiy ilovalar do‘koni va bankning rasmiy ko‘rsatmalaridan foydalanish", "SMS kodni ilovaga kiritish", "Telefon sozlamalarini unga berish"], answer: 1, explanation: "Markaziy bank noma’lum shaxs yuborgan ilovalarni o‘rnatmaslik, ilovalarni rasmiy manbadan olish kerakligini ta’kidlaydi." },
        { topic: "safety", label: "Raqamli xavfsizlik", question: "Karta PIN-kodi yoki CVV raqamini kimga berish kerak?", options: ["Telefon qilgan bank xodimiga", "Sovrin beruvchi tashkilotga", "Hech kimga; ularni maxfiy saqlash kerak", "Faqat messenjerda yozish mumkin"], answer: 2, explanation: "PIN, CVV va bir martalik kodlar maxfiy ma’lumotlar. Ularni telefon, xabar yoki shubhali saytda bermang." },
    ];

    const app = document.querySelector("[data-quiz-app]");
    if (!app) return;

    const startPanel = app.querySelector("[data-quiz-start-panel]");
    const gamePanel = app.querySelector("[data-quiz-game]");
    const resultPanel = app.querySelector("[data-quiz-result]");
    const topicSelect = app.querySelector("#quizTopic");
    const questionMeta = app.querySelector("[data-question-meta]");
    const questionText = app.querySelector("[data-question]");
    const options = app.querySelector("[data-options]");
    const feedback = app.querySelector("[data-feedback]");
    const progress = app.querySelector("[data-progress]");
    const nextButton = app.querySelector("[data-next-question]");
    const scoreTitle = app.querySelector("[data-score-title]");
    const scoreCopy = app.querySelector("[data-score-copy]");
    const requestedTopic = new URLSearchParams(window.location.search).get("topic");
    if (["economics", "finance", "business", "safety"].includes(requestedTopic)) topicSelect.value = requestedTopic;
    let queue = [];
    let current = 0;
    let score = 0;

    function shuffle(items) {
        const copy = [...items];
        for (let index = copy.length - 1; index > 0; index -= 1) {
            const swap = Math.floor(Math.random() * (index + 1));
            [copy[index], copy[swap]] = [copy[swap], copy[index]];
        }
        return copy;
    }

    function startQuiz() {
        const topic = topicSelect.value;
        const pool = questions.filter((item) => topic === "all" || item.topic === topic);
        queue = shuffle(pool).slice(0, Math.min(5, pool.length));
        current = 0;
        score = 0;
        startPanel.hidden = true;
        resultPanel.hidden = true;
        gamePanel.hidden = false;
        renderQuestion();
    }

    function renderQuestion() {
        const item = queue[current];
        questionMeta.textContent = `Savol ${current + 1}/${queue.length} · ${item.label}`;
        questionText.textContent = item.question;
        progress.style.width = `${(current / queue.length) * 100}%`;
        feedback.textContent = "";
        nextButton.hidden = true;
        options.replaceChildren();

        item.options.forEach((text, index) => {
            const button = document.createElement("button");
            button.type = "button";
            button.className = "quiz-option";
            button.textContent = text;
            button.addEventListener("click", () => answer(index, button));
            options.append(button);
        });
    }

    function answer(selected, selectedButton) {
        const item = queue[current];
        const buttons = [...options.querySelectorAll("button")];
        buttons.forEach((button) => { button.disabled = true; });
        const correctButton = buttons[item.answer];
        correctButton.classList.add("is-correct");

        if (selected === item.answer) {
            score += 1;
            feedback.textContent = `To‘g‘ri. ${item.explanation}`;
        } else {
            selectedButton.classList.add("is-wrong");
            feedback.textContent = `To‘g‘ri javob: ${item.options[item.answer]}. ${item.explanation}`;
        }

        nextButton.textContent = current + 1 === queue.length ? "Natijani ko‘rish" : "Keyingi savol";
        nextButton.hidden = false;
    }

    function showResult() {
        gamePanel.hidden = true;
        resultPanel.hidden = false;
        scoreTitle.textContent = `${score}/${queue.length} ta to‘g‘ri javob`;
        const percent = Math.round((score / queue.length) * 100);
        scoreCopy.textContent = percent === 100
            ? "A’lo! Bu mavzudagi tushunchalarni yaxshi bilasiz."
            : percent >= 60
                ? "Yaxshi natija. Izohlarni ko‘rib, bilimni mustahkamlang."
                : "Yaxshi boshlanish. Mavzuga oid maqolalarni o‘qib, yana urinib ko‘ring.";
    }

    app.querySelector("[data-start-quiz]").addEventListener("click", startQuiz);
    app.querySelector("[data-restart-quiz]").addEventListener("click", () => {
        resultPanel.hidden = true;
        startPanel.hidden = false;
        topicSelect.focus();
    });
    nextButton.addEventListener("click", () => {
        current += 1;
        if (current < queue.length) renderQuestion();
        else showResult();
    });
})();
