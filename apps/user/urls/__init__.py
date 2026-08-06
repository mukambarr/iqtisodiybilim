from django.urls import path, include


urlpatterns = [
    path('', include('apps.user.urls.auth')),
    path('', include('apps.user.urls.changes')),
    path('', include('apps.user.urls.others')),
]
