from django.shortcuts import render
from django.http import HttpResponse

songgi_yangiliklar = [
    {
        "title": "Python Backend Dasturlashga Kirish",
        "date": "15 Mart, 2024",
        "content": "Python – boshlovchilar uchun eng qulay va kuchli backend tillaridan biridir. Avvaliga HTTP, server va API nima ekanini tushunib oling. Keyin Flask yoki FastAPI kabi engil framework bilan kichik REST API yozib ko‘ring. Har kuni biror kichik endpoint yozish – o‘rganishni tezlashtiradi."
    },
    {
        "title": "Nega API Muhim?",
        "date": "10 Mart, 2024",
        "content": "API – backendning yuragi. U frontend bilan muloqot qiladi, ma’lumotlarni yuboradi va qaytaradi. Agar yaxshi API qursangiz, frontendchilar sizni qahramondek ko‘radi. Maslahat: Postman yoki Thunder Client’da API’laringizni test qilib turing – bu ishlab chiqarishda xatolarni kamaytiradi."
    },
    {
        "title": "Birinchi Backend Loyihangiz",
        "date": "5 Mart, 2024",
        "content": "Birinchi backend loyihangizni yaratish – haqiqiy dasturchilikni his qilishning eng yaxshi usuli. Masalan, oddiy “To-do list” REST API qiling: foydalanuvchi yaratadi, o‘chiradi, yangilaydi. Kodni GitHub’ga yuklashni unutmang – portfolio uchun juda foydali!"
    }
]

sport_postlari = [
   {
    "title": "Sportning Sog‘liq Uchun Foydasi",
    "date": "20 Mart, 2024",
    "content": "Har kuni kamida 30 daqiqa sport bilan shug‘ullanish yurakni sog‘lom qiladi, stressni kamaytiradi va energiyani oshiradi. Yugurish, suzish yoki oddiygina piyoda yurish ham katta foyda beradi. Eng muhimi – muntazamlikni saqlash."
},
{
    "title": "Jismoniy Mashqlarni Boshlash Uchun Maslahatlar",
    "date": "18 Mart, 2024",
    "content": "Sportni endi boshlayotgan bo‘lsangiz, og‘ir mashqlardan emas, yengil mashqlardan boshlang. Masalan, ertalab 10 daqiqa yugurish yoki push-up qilish. Vaqt o‘tishi bilan mashqlarni asta-sekin ko‘paytiring. Bu usul tanani charchatmaydi va odat shakllantiradi."
},
{
    "title": "Jamoaviy Sportning Afzalliklari",
    "date": "12 Mart, 2024",
    "content": "Futbol, basketbol yoki voleybol kabi jamoaviy sportlar nafaqat tanani, balki ijtimoiy ko‘nikmalarni ham rivojlantiradi. Do‘stlar bilan birgalikda shug‘ullanish motivatsiyani oshiradi va sportni yanada qiziqarli qiladi."
} 

]

dasturlash_postlari = [
    {
    "title": "Dasturlashni Qayerdan Boshlash Kerak?",
    "date": "28 Mart, 2024",
    "content": "Agar yangi boshlayotgan bo‘lsangiz, Python eng yaxshi tanlov. Avval oddiy tushunchalar: o‘zgaruvchi, sikl va shart operatorlarini o‘rganing. Keyin kichik loyihalar qiling – amaliyot nazariyadan tezroq o‘rgatadi."
},
{
    "title": "Nega GitHub Muhim?",
    "date": "24 Mart, 2024",
    "content": "GitHub – dasturchilar uchun portfel. Kodingizni GitHub’ga yuklasangiz, boshqa dasturchilar uni ko‘rishi va foydalanishi mumkin. Shuningdek, ishga kirishda GitHub profilingiz kuchli hujjat sifatida xizmat qiladi."
},
{
    "title": "API Bilan Ishlashni O‘rganing",
    "date": "21 Mart, 2024",
    "content": "API dasturlashda ko‘prik vazifasini bajaradi – turli dasturlar o‘zaro ma’lumot almashadi. Masalan, ob-havo API orqali siz shahardagi haroratni dasturga olib kira olasiz. Shunday qilib, API’ni o‘rganish – zamonaviy dasturlashning asosiy qadami."
}
]


# Create your views here.
def index(request):
    data = {
        "posts" : songgi_yangiliklar

    }
    return render(request, "blog/index.html", data)

def sport(request):
    data = {
        "posts" : sport_postlari
    }
    return render(request, "blog/sport.html", data)

def dasturlash(request):
    data = {
        "posts" : dasturlash_postlari
    }
    return render(request, "blog/dasturlash.html", data)