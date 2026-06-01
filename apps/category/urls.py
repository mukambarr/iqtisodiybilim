from django.urls import path

from .views import CategoryPageView


app_name = 'category'


urlpatterns = [
    path('categories/<slug:category_slug>/', CategoryPageView.as_view(), name='categories'),
]
