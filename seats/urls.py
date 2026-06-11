from django.urls import path
from .views import SeatListView, AvailableSeatListView

urlpatterns = [
    path('', SeatListView.as_view()),
    path('available/', AvailableSeatListView.as_view()),
]