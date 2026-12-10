from django.urls import path

from . import views


urlpatterns = [
    path("tools/", views.tools_home, name="tools_home"),
    path("calculators/", views.calculators, name="calculators"),
    path("quiz/", views.quiz, name="quiz"),
    path("glossary/", views.glossary, name="glossary"),
    path("indicators/", views.indicators, name="indicators"),
]
