from django.urls import path

from ..views.saved_articles_list import SavedArticlesView
from ..views.toggle_save_article import ToggleSaveArticleView


urlpatterns = [
    path('articles/article-detail/toggle-save-article/<int:article_id>/', ToggleSaveArticleView.as_view(), name='toggle_save_article'),
    path('my-profile/saved-articles/', SavedArticlesView.as_view(), name='saved_articles'),
]
