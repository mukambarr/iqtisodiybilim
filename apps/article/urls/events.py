from django.urls import path

from ..views.event import (
    EventListView,
    EventDetailView,
)


urlpatterns = [
    path('events/', EventListView.as_view(), name='event_list'),
    path('event-detail/<slug:slug>/', EventDetailView.as_view(), name='event_detail'),
]
