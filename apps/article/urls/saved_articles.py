from django.urls import path

from ..views.saved_articles import (
    ToggleSaveArticleView,
    SavedArticlesView,
)


urlpatterns = [
    path('toggle-save-article/<int:article_id>/',
         ToggleSaveArticleView.as_view(), name='toggle_save_article'),
    path('saved-articles/', SavedArticlesView.as_view(), name='saved_articles'),
]
