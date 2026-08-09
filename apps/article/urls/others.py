from django.urls import path

from ..views.others import (
    HomeView,
    AboutView,
    DeleteCommentView,
)


urlpatterns = [
    path('about/', AboutView.as_view(), name='about'),
    path('', HomeView.as_view(), name='home'),
    path('articles/comments/delete-comment/<int:comment_id>/',
         DeleteCommentView.as_view(), name='delete_comment'),
]
