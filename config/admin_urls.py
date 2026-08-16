from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.shortcuts import redirect, render
from django.urls import path

urlpatterns = [
    path('', admin.site.urls),
    path('home/', lambda request: redirect('/'), name='home'),
    path('logout/', LogoutView.as_view(next_page='/'), name='admin_logout'),
]

def custom_admin_page_not_found_view(request, exception=None):
    return render(request, 'admin_404.html', status=404)

handler404 = custom_admin_page_not_found_view