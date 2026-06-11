from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.generics import RetrieveAPIView, ListAPIView

from .models import Reservation
from .serializers import ReservationSerializer


class ReservationListCreateView(generics.ListCreateAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer


class ReservationDetailView(RetrieveAPIView):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer


class ConfirmReservationView(APIView):

    def post(self, request, pk):
        reservation = Reservation.objects.get(id=pk)

        reservation.status = "confirmed"
        reservation.save()

        return Response({
            "message": "Reservation confirmed"
        })


class CancelReservationView(APIView):

    def post(self, request, pk):
        reservation = Reservation.objects.get(id=pk)

        reservation.status = "cancelled"

        seat = reservation.seat
        seat.status = "available"
        seat.save()

        reservation.save()

        return Response({
            "message": "Reservation cancelled"
        })


class CustomerBookingHistoryView(ListAPIView):
    serializer_class = ReservationSerializer

    def get_queryset(self):
        customer_id = self.kwargs['customer_id']
        return Reservation.objects.filter(customer_id=customer_id)