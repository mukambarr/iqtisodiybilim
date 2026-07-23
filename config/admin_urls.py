from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("217bef39-7b23-4d4f-9323-7feacde6c0ac/", admin.site.urls),
]

handler404 = 'config.errors.page_not_found_view'