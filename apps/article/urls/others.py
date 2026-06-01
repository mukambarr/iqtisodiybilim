from django.urls import path

from ..views.others import (
    HomePage,
    AboutPageView,
    DeleteComment,
)


urlpatterns = [
    path('about/', AboutPageView.as_view(), name='about'),
    path('', HomePage.as_view(), name='home'),
    path('delete-comment/<int:comment_id>/',
         DeleteComment.as_view(), name='delete-comment'),
]
