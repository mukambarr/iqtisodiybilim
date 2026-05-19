from django.urls import path

from .views import (
    ArticleDetailPage,
    ArticleListPage,
    HomePage,
    AboutPageView,
    DeleteComment,
    ToggleSaveArticleView,
    SavedArticlesView,
)


app_name = 'article'


urlpatterns = [
    path('article-detail/<slug:slug>/',
         ArticleDetailPage.as_view(), name='article-detail'),
    path('articles/', ArticleListPage.as_view(), name='articles'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('', HomePage.as_view(), name='home'),
    path('delete-comment/<int:comment_id>/',
         DeleteComment.as_view(), name='delete-comment'),
    path('toggle-save-article/<int:article_id>/',
         ToggleSaveArticleView.as_view(), name='toggle-save-article'),
    path('saved-articles/', SavedArticlesView.as_view(), name='saved-articles'),
]
