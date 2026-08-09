from django.urls import path

from ..views.events import (
    EventListView,
    EventDetailView,
)


urlpatterns = [
    path('events/', EventListView.as_view(), name='events'),
    path('events/event-detail/<slug:event_slug>/', EventDetailView.as_view(), name='event_detail'),
]
