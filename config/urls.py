from django.urls import path, include

urlpatterns = [
    path('', include('apps.user.urls')),
    path('', include('apps.category.urls')),
    path('', include('apps.contact.urls')),
    path('', include('apps.article.urls')),
]

handler404 = 'config.errors.custom_page_not_found_view'