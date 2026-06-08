from django.urls import path, include


app_name = 'user'


urlpatterns = [
    path('', include('apps.user.urls.auth')),
    path('', include('apps.user.urls.changes')),
    path('', include('apps.user.urls.others')),
    path('', include('apps.user.urls.verify')),
    path('', include('apps.user.urls.two_fa')),
]
