from django.urls import path

from .views import CategoryPageView


app_name = 'category'


urlpatterns = [
    path('categories/<slug:slug>/', CategoryPageView.as_view(), name='categories'),
]
