from django.contrib import messages
from django.shortcuts import redirect, render
from django.views import View

from ..forms.comment import CommentForm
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
            comment = form.save(commit=False)
            comment.user = request.user
            comment.article = article
            comment.save()

            messages.success(
                request,
                "Izohingiz uchun rahmat",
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
