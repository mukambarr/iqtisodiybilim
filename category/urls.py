from django.urls import path

from .views import CategoryPageView


urlpatterns = [
    path('categories/<slug:slug>/', CategoryPageView.as_view(), name='categories'),
]
