from django.urls import path

from ..views.contact import ContactView


urlpatterns = [
    path('contact/', ContactView.as_view(), name='contact')
]
