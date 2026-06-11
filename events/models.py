from django.db import models
from venues.models import Venue

class Event(models.Model):

    EVENT_TYPES = (
        ('Concert', 'Concert'),
        ('Movie', 'Movie'),
        ('Sports', 'Sports'),
        ('Theatre', 'Theatre'),
        ('Live Show', 'Live Show'),
    )

    event_name = models.CharField(max_length=100)

    event_type = models.CharField(
        max_length=20,
        choices=EVENT_TYPES
    )

    venue = models.ForeignKey(
        Venue,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    time = models.TimeField()

    ticket_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.event_name