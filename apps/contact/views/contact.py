from django.contrib import messages

from django.urls import reverse_lazy

from django.views.generic import FormView

from ..forms.contact import ContactForm


class ContactView(FormView):
    template_name = 'pages/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact:contact')

    def form_valid(self, form):
        form.save()
        messages.success(
            self.request, 'Sizning xabaringiz muvaffaqiyatli yuborildi!')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(
            self.request,
            "Xatolik yuz berdi. Iltimos, ma'lumotlarni tekshirib qayta urinib ko'ring.")
        return super().form_invalid(form)
