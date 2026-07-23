from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("", admin.site.urls),
]

handler404 = 'config.errors.page_not_found_view'