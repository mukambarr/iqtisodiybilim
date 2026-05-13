from django.shortcuts import render, redirect
from django.views import View
from .models import Contact
from django.contrib import messages


class ContactView(View):
    def get(self, request):
        return render(request, 'contact.html')
    
    def post(self, request):
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if not all([full_name, email, message]):
            messages.error(request, "Xabar yuborishdan oldin barcha kerakli maydonlarni to'ldiring")
            return redirect('contact')

        Contact.objects.create(full_name=full_name, email=email, message=message)

        messages.success(request, "Xabaringiz muvaffaqiyatli yuborildi. Biz sizga imkon qadar tezroq javob beramiz")

        return redirect('contact')
