from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import FormView
from ..forms.contact import ContactForm


class ContactView(FormView):
    template_name = 'contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact')

    def form_valid(self, form):
        form.save()
        messages.success(self.request, "Xabaringiz yuborildi!, Tez orada ko'rib chiqamiz")
        return super().form_valid(form)
