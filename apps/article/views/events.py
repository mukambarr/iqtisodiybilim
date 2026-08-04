from django.views.generic import ListView, DetailView

from ..models.event import Event


class EventListView(ListView):
    model = Event
    template_name = 'events.html'
    context_object_name = 'events'


class EventDetailView(DetailView):
    model = Event
    template_name = 'event_detail.html'
    context_object_name = 'event'
    slug_url_kwarg = 'event_slug'
