from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.shortcuts import redirect
from django.urls import path

from .errors import custom_admin_page_not_found_view

urlpatterns = [
    path('', admin.site.urls),
    path('home/', lambda request: redirect('/'), name='home'),
    path('logout/', LogoutView.as_view(next_page='/'), name='admin_logout'),
]

handler404 = custom_admin_page_not_found_view