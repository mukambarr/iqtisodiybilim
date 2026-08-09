from django.urls import path

from ..views.categories import CategoryView


urlpatterns = [
    path(
        'articles/categories/<slug:category_slug>/',
        CategoryView.as_view(),
        name='categories'),
]
