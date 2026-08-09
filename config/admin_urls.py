from django.contrib import admin
from django.contrib.auth import views
from django.urls import path

urlpatterns = [
    path('', admin.site.urls),
    path('logout/', views.LogoutView.as_view(next_page='/'), name='admin_logout'),
]

handler404 = 'config.errors.custom_page_not_found_view'