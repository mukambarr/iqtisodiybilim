from django.urls import path, include


urlpatterns = [
    path('', include('apps.article.urls.articles')),
    path('', include('apps.article.urls.template_views')),
    path('', include('apps.article.urls.saved_articles')),
    path('', include('apps.article.urls.events')),
    path('', include('apps.article.urls.comments')),
]
