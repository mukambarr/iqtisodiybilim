from django.urls import path, include


app_name = 'category'


urlpatterns = [
    path('', include('apps.category.urls.categories')),
]
