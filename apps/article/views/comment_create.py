from django.contrib import messages
from django.shortcuts import redirect, render
from django.views import View

from ..forms.comment import CommentForm
<<<<<<< HEAD
from ..models.comment import Comment
=======
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
from ..utils.article import get_article
from ..utils.article_detail import get_article_detail_context


class CommentCreateView(View):
    template_name = "article_detail.html"

    def post(self, request, article_slug):
        if not request.user.is_authenticated:
            messages.info(
                request,
                "Izoh qoldirish uchun profilingizga kiring",
            )
            return redirect("login")

        article = get_article(article_slug)
        form = CommentForm(request.POST)

        if form.is_valid():
<<<<<<< HEAD
            comment = Comment.objects.filter(
                article=article,
                user=request.user,
            ).order_by("-created_at").first()
            if comment is None:
                comment = form.save(commit=False)
                comment.user = request.user
                comment.article = article
                comment.save()
                success_message = "Izohingiz uchun rahmat"
            else:
                comment.rate = form.cleaned_data["rate"]
                comment.comment = form.cleaned_data["comment"]
                comment.save(update_fields=["rate", "comment"])
                success_message = "Avvalgi izohingiz va bahoyingiz yangilandi"

            messages.success(
                request,
                success_message,
=======
            comment = form.save(commit=False)
            comment.user = request.user
            comment.article = article
            comment.save()

            messages.success(
                request,
                "Izohingiz uchun rahmat",
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c
            )

            return redirect(article.get_absolute_url())

        context = get_article_detail_context(
            request,
            article,
            form,
        )

        return render(
            request,
            self.template_name,
            context,
        )
