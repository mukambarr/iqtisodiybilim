from django.urls import path

from ..views.comment_create import CommentCreateView
from ..views.delete_comment import DeleteCommentView


urlpatterns = [
    path("articles/<slug:article_slug>/comment/", CommentCreateView.as_view(), name="comment_create"),
    path('articles/comments/delete-comment/<int:comment_id>/', DeleteCommentView.as_view(), name='delete_comment'),
]
