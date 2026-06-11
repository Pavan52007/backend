from django.db import models
from events.models import Event

class Seat(models.Model):

    STATUS_CHOICES = (
        ('available', 'Available'),
        ('reserved', 'Reserved'),
        ('booked', 'Booked'),
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE
    )

    seat_number = models.CharField(max_length=20)

    section = models.CharField(max_length=10)

    row = models.CharField(max_length=10)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='available'
    )

    def __str__(self):
        return f"{self.section}-{self.row}-{self.seat_number}"