from django.views.generic import DetailView
from ..models.event import Event


class EventDetailView(DetailView):
    model = Event
    template_name = 'event_detail.html'
    context_object_name = 'event'
    slug_url_kwarg = 'event_slug'
