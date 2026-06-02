from django.urls import path

from ..views.categories import CategoryPageView


urlpatterns = [
    path(
        'categories/<slug:category_slug>/',
        CategoryPageView.as_view(),
        name='categories'),
]
