from django.views.generic import ListView
from ..models.event import Event


class EventListView(ListView):
    model = Event
    template_name = 'events.html'
    context_object_name = 'events'
    ordering = ['-id']
    paginate_by = 3
