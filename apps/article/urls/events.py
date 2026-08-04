from django.urls import path

from ..views.event import (
    EventListView,
    EventDetailView,
)


urlpatterns = [
    path('events/', EventListView.as_view(), name='events'),
    path('event-detail/<slug:event_slug>/', EventDetailView.as_view(), name='event_detail'),
]
