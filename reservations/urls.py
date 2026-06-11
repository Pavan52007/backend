from django.urls import path
from .views import (
    ReservationListCreateView,
    ReservationDetailView,
    ConfirmReservationView,
    CancelReservationView,
    CustomerBookingHistoryView
)

urlpatterns = [
    path('', ReservationListCreateView.as_view()),
    path('<int:pk>/', ReservationDetailView.as_view()),
    path('<int:pk>/confirm/', ConfirmReservationView.as_view()),
    path('<int:pk>/cancel/', CancelReservationView.as_view()),
    path('customer/<int:customer_id>/bookings/', CustomerBookingHistoryView.as_view()),
]