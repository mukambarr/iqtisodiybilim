from django.urls import path

from ..views.articles import (
    ArticleDetailPage,
    ArticleListPage,
)


urlpatterns = [
    path('article-detail/<slug:article_slug>/',
         ArticleDetailPage.as_view(), name='article-detail'),
    path('articles/', ArticleListPage.as_view(), name='articles'),
]
