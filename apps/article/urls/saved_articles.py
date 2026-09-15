from django.urls import path

from ..views.saved_articles_list import SavedArticlesView
from ..views.toggle_save_article import ToggleSaveArticleView


urlpatterns = [
    path('articles/<int:article_id>/toggle-save/', ToggleSaveArticleView.as_view(), name='toggle_save_article'),
    path('profile/saved-articles/', SavedArticlesView.as_view(), name='saved_articles'),
]
