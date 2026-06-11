from django.db import models
from django.core.exceptions import ValidationError
from accounts.models import User
from seats.models import Seat


class Reservation(models.Model):

    STATUS_CHOICES = (
        ('reserved', 'Reserved'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    )

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    seat = models.ForeignKey(
        Seat,
        on_delete=models.CASCADE
    )

    booking_date = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='reserved'
    )

    def clean(self):
        if self.seat.status != "available":
            raise ValidationError("Seat is already reserved")

    def save(self, *args, **kwargs):
        self.clean()

        self.seat.status = "reserved"
        self.seat.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.customer.username} - {self.seat}"