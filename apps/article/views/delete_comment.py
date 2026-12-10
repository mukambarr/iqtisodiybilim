from django.contrib import messages
<<<<<<< HEAD
from django.contrib.auth.mixins import LoginRequiredMixin
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from ..models.comment import Comment


<<<<<<< HEAD
class DeleteCommentView(LoginRequiredMixin, View):
    def post(self, request, comment_id):
        comment = get_object_or_404(
            Comment.objects.select_related('article'), id=comment_id)
        if comment.user_id != request.user.id:
            return redirect(comment.article.get_absolute_url())
=======
class DeleteCommentView(View):
    def post(self, request, comment_id):
        comment = get_object_or_404(
            Comment.objects.select_related('article'), id=comment_id)
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
        comment.delete()
        messages.success(request, "Izohingiz o'chirildi")
        return redirect(comment.article.get_absolute_url())
