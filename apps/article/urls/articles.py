from django.urls import path

from ..views.article_detail import ArticleDetailView
from ..views.article_list import ArticleListView


urlpatterns = [
    path('articles/', ArticleListView.as_view(), name='articles'),
    path('articles/<slug:article_slug>/', ArticleDetailView.as_view(), name='article_detail'),
]
