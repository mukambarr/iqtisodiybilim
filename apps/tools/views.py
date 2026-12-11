import json
from decimal import Decimal, InvalidOperation
from urllib.error import URLError
from urllib.request import Request, urlopen

from django.core.cache import cache
from django.shortcuts import render


CBU_RATES_URL = "https://cbu.uz/oz/arkhiv-kursov-valyut/json/"
RATE_CACHE_KEY = "learning_tools:cbu_rates:fresh"
LAST_GOOD_CACHE_KEY = "learning_tools:cbu_rates:last_good"
FEATURED_CURRENCIES = {
    "USD": "AQSh dollari",
    "EUR": "Yevro",
    "RUB": "Rossiya rubli",
    "CNY": "Xitoy yuani",
    "GBP": "Britaniya funt sterlingi",
}

GLOSSARY_TERMS = [
    {"term": "Asosiy stavka", "category": "Pul va moliya", "definition": "Markaziy bank belgilaydigan tayanch foiz stavkasi. U pul bozoridagi boshqa foizlarga ta’sir qilishi mumkin."},
    {"term": "Aktiv", "category": "Biznes", "definition": "Qiymatga ega va kelajakda foyda keltirishi mumkin bo‘lgan resurs: masalan, pul, bino yoki uskuna."},
    {"term": "Budjet", "category": "Pul va moliya", "definition": "Muayyan davr uchun rejalashtirilgan daromad va xarajatlar ro‘yxati."},
    {"term": "Daromad", "category": "Biznes", "definition": "Tovar sotish, xizmat ko‘rsatish, ish haqi yoki boshqa manbalardan olingan pul tushumi."},
    {"term": "Doimiy xarajat", "category": "Biznes", "definition": "Sotilgan mahsulot soniga qisqa muddatda bevosita bog‘liq bo‘lmagan xarajat, masalan ijara yoki oylik xizmat haqi."},
    {"term": "Deflyatsiya", "category": "Iqtisodiyot", "definition": "Tovar va xizmatlar umumiy narx darajasining vaqt davomida pasayishi."},
    {"term": "Diversifikatsiya", "category": "Pul va moliya", "definition": "Xavfni kamaytirish uchun mablag‘ yoki faoliyatni turli yo‘nalishlarga taqsimlash."},
    {"term": "Foiz stavkasi", "category": "Pul va moliya", "definition": "Qarz yoki omonat summasiga nisbatan foizda ifodalanadigan to‘lov yoki daromad."},
    {"term": "Foyda", "category": "Biznes", "definition": "Daromaddan xarajatlar ayrilgandan keyin qoladigan mablag‘."},
    {"term": "Inflyatsiya", "category": "Iqtisodiyot", "definition": "Tovar va xizmatlarning umumiy narx darajasi ko‘tarilishi natijasida pulning xarid quvvati pasayishi."},
    {"term": "Investitsiya", "category": "Pul va moliya", "definition": "Kelajakda daromad yoki boshqa foyda olish maqsadida mablag‘ yoki resurs kiritish."},
    {"term": "Ishlab chiqarish samaradorligi", "category": "Biznes", "definition": "Mavjud resurslardan foydalanib qancha mahsulot yoki xizmat yaratilganini ko‘rsatuvchi nisbat."},
    {"term": "Kredit", "category": "Pul va moliya", "definition": "Qaytarish sharti bilan ma’lum muddatga beriladigan qarz mablag‘i; shartlarda foiz va to‘lovlar bo‘lishi mumkin."},
    {"term": "Likvidlik", "category": "Pul va moliya", "definition": "Aktivni katta qiymat yo‘qotmasdan tezda pulga aylantirish imkoniyati."},
    {"term": "Majburiyat", "category": "Biznes", "definition": "Korxona yoki shaxs kelajakda bajarishi kerak bo‘lgan qarz yoki boshqa to‘lov."},
    {"term": "Murakkab foiz", "category": "Pul va moliya", "definition": "Foiz asosiy summaga qo‘shilib, keyingi davrlarda foiz ham shu yig‘ilgan summadan hisoblanishi."},
    {"term": "Muqobil xarajat", "category": "Iqtisodiyot", "definition": "Bir tanlovni qilganda voz kechilgan eng yaxshi boshqa imkoniyatning qiymati."},
    {"term": "Narx", "category": "Bozor", "definition": "Tovar yoki xizmatni olish uchun to‘lanadigan pul miqdori."},
    {"term": "Pul oqimi", "category": "Biznes", "definition": "Muayyan davrda biznesga kirgan va undan chiqqan pul harakati. Pul oqimi foyda bilan bir xil tushuncha emas."},
    {"term": "Aylanma mablag‘", "category": "Biznes", "definition": "Kundalik faoliyat, masalan tovar xaridi, ish haqi va joriy to‘lovlarni qoplash uchun foydalaniladigan mablag‘."},
    {"term": "Tannarx", "category": "Biznes", "definition": "Mahsulot ishlab chiqarish yoki xizmat ko‘rsatish uchun sarflangan xarajatlar yig‘indisi."},
    {"term": "Talab", "category": "Bozor", "definition": "Xaridorlarning muayyan narxda tovar yoki xizmatni sotib olish istagi va imkoniyati."},
    {"term": "Taklif", "category": "Bozor", "definition": "Sotuvchilarning muayyan narxda bozorga chiqarishga tayyor bo‘lgan tovar yoki xizmat miqdori."},
    {"term": "Valyuta kursi", "category": "Pul va moliya", "definition": "Bir valyutaning boshqa valyutadagi qiymati. Rasmiy kurs banklarning sotib olish yoki sotish narxiga teng bo‘lmasligi mumkin."},
    {"term": "Xarajat", "category": "Biznes", "definition": "Daromad olish yoki ehtiyojni qondirish uchun sarflangan pul va boshqa resurslar."},
    {"term": "O‘zgaruvchan xarajat", "category": "Biznes", "definition": "Ishlab chiqarish yoki sotuv miqdori o‘zgarganda odatda shu miqdorga qarab o‘zgaradigan xarajat, masalan bir dona mahsulot xomashyosi."},
    {"term": "Zararsizlik nuqtasi", "category": "Biznes", "definition": "Tushum xarajatlarni qoplab, soddalashtirilgan hisobda foyda ham, zarar ham bo‘lmaydigan sotuv hajmi."},
    {"term": "Xarid quvvati", "category": "Iqtisodiyot", "definition": "Muayyan pul miqdoriga qancha tovar va xizmat sotib olish mumkinligini bildiradi."},
    {"term": "YaIM", "category": "Iqtisodiyot", "definition": "Yalpi ichki mahsulot: mamlakat hududida ma’lum davrda ishlab chiqarilgan yakuniy tovar va xizmatlarning bozor qiymati."},
    {"term": "Jamg‘arma", "category": "Pul va moliya", "definition": "Kelajakdagi maqsadlar yoki kutilmagan xarajatlar uchun sarflanmay, yig‘ib boriladigan mablag‘."},
]


def tools_home(request):
    return render(request, "tools/index.html")


def calculators(request):
    return render(request, "tools/calculators.html")


def learning(request):
    return render(request, "tools/learning.html")


def quiz(request):
    return render(request, "tools/quiz.html")


def glossary(request):
    categories = sorted({term["category"] for term in GLOSSARY_TERMS})
    return render(request, "tools/glossary.html", {
        "terms": GLOSSARY_TERMS,
        "categories": categories,
    })


def _get_cbu_rates():
    fresh = cache.get(RATE_CACHE_KEY)
    if fresh:
        return fresh

    try:
        request = Request(
            CBU_RATES_URL,
            headers={"Accept": "application/json", "User-Agent": "IqtisodiyBilim/1.0"},
        )
        with urlopen(request, timeout=4) as response:
            payload = json.loads(response.read().decode("utf-8"))

        if not isinstance(payload, list):
            raise ValueError("Unexpected response from CBU")

        rates = []
        date = ""
        for item in payload:
            code = item.get("Ccy")
            if code not in FEATURED_CURRENCIES:
                continue
            nominal = Decimal(str(item.get("Nominal", "1")))
            if nominal <= 0:
                continue
            rate = Decimal(str(item["Rate"])) / nominal
            change = Decimal(str(item.get("Diff", "0"))) / nominal
            date = date or str(item.get("Date", ""))
            rates.append({
                "code": code,
                "label": FEATURED_CURRENCIES[code],
                "value": float(rate),
                "change_text": f"{change:+f}",
                "trend": "up" if change > 0 else "down" if change < 0 else "flat",
            })

        if not rates:
            raise ValueError("No featured rates in CBU response")

        result = {"rates": rates, "date": date, "stale": False, "error": False}
        cache.set(RATE_CACHE_KEY, result, 1800)
        cache.set(LAST_GOOD_CACHE_KEY, result, 604800)
        return result
    except (OSError, TimeoutError, ValueError, TypeError, KeyError, InvalidOperation):
        last_good = cache.get(LAST_GOOD_CACHE_KEY)
        if last_good:
            stale = dict(last_good)
            stale["stale"] = True
            return stale
        return {"rates": [], "date": "", "stale": False, "error": True}


def indicators(request):
    return render(request, "tools/indicators.html", {
        "rate_data": _get_cbu_rates(),
    })
