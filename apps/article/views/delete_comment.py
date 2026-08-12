from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from ..models.comment import Comment


class DeleteCommentView(View):
    def post(self, request, comment_id):
        comment = get_object_or_404(
            Comment.objects.select_related('article'), id=comment_id)
        comment.delete()
        messages.success(request, "Izohingiz o'chirildi")
        return redirect(comment.article.get_absolute_url())
