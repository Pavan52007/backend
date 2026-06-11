from rest_framework.generics import ListAPIView
from .models import Event
from .serializers import EventSerializer


class EventListView(ListAPIView):

    serializer_class = EventSerializer

    def get_queryset(self):
        queryset = Event.objects.all()

        event_name = self.request.GET.get('event_name')
        event_type = self.request.GET.get('event_type')
        date = self.request.GET.get('date')

        if event_name:
            queryset = queryset.filter(
                event_name__icontains=event_name
            )

        if event_type:
            queryset = queryset.filter(
                event_type__icontains=event_type
            )

        if date:
            queryset = queryset.filter(
                date=date
            )

        return queryset