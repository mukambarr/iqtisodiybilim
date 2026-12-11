from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.article.models.article import Article
from apps.article.models.event import Event
from apps.category.models.categories import Category


class StaticViewSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return [
            "home",
            "about",
            "articles",
            "events",
            "tools_home",
            "calculators",
            "quiz",
            "glossary",
            "indicators",
            "learning",
        ]

    def location(self, item):
        return reverse(item)


class ArticleSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return Article.objects.order_by("-created_at")

    def lastmod(self, item):
        return item.created_at


class EventSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.6

    def items(self):
        return Event.objects.order_by("-created_at")

    def lastmod(self, item):
        return item.created_at


class CategorySitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return Category.objects.filter(article_category__isnull=False).distinct().order_by("slug")

    def location(self, item):
        return reverse("categories", kwargs={"category_slug": item.slug})


sitemaps = {
    "static": StaticViewSitemap,
    "articles": ArticleSitemap,
    "events": EventSitemap,
    "categories": CategorySitemap,
}
