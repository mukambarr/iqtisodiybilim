from django.urls import path

from ..views.article_detail import (
    ArticleDetailView
)

from ..views.article_list import (
    ArticleListView
)

from ..views.comment_create import (
    CommentCreateView
)


urlpatterns = [
    path('articles/', ArticleListView.as_view(), name='articles'),
    path('articles/article-detail/<slug:article_slug>/', ArticleDetailView.as_view(), name='article_detail'),
    path("articles/<slug:article_slug>/comment/", CommentCreateView.as_view(), name="comment_create"),
]
