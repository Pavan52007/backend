from rest_framework.generics import ListAPIView
from .models import Seat
from .serializers import SeatSerializer

class SeatListView(ListAPIView):

    queryset = Seat.objects.all()
    serializer_class = SeatSerializer
from rest_framework.generics import ListAPIView
from .models import Seat
from .serializers import SeatSerializer

class AvailableSeatListView(ListAPIView):
    queryset = Seat.objects.filter(status='available')
    serializer_class = SeatSerializer