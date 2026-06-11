from django.db import models

class Venue(models.Model):

    venue_name = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    capacity = models.IntegerField()

    def __str__(self):
        return self.venue_name