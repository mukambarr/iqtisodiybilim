from django.contrib import admin
from django.contrib.auth import views
from django.urls import path

urlpatterns = [
    path('logout/', views.LogoutView.as_view(next_page='/'), name='admin_logout'),
    path('', admin.site.urls),
]

handler404 = 'config.errors.custom_page_not_found_view'