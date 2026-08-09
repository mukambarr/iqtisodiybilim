from django.urls import path

from ..views.articles import (
    ArticleDetailView,
    ArticleListView,
)


urlpatterns = [
    path('articles/article-detail/<slug:article_slug>/',
         ArticleDetailView.as_view(), name='article_detail'),
    path('articles/', ArticleListView.as_view(), name='articles'),
]
