from ..models.event import Event


def get_latest_events():
    return Event.objects.order_by("-created_at")[:3]
