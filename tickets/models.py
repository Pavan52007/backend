from django.db import models
from reservations.models import Reservation
import qrcode
from io import BytesIO
from django.core.files import File

class Ticket(models.Model):
    reservation = models.OneToOneField(
        Reservation,
        on_delete=models.CASCADE
    )

    qr_code = models.ImageField(
        upload_to='qr_codes/',
        blank=True,
        null=True
    )

    purchase_date = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.qr_code:
            qr = qrcode.make(
                f"Ticket ID: {self.id}, Reservation: {self.reservation}"
            )

            buffer = BytesIO()
            qr.save(buffer, format='PNG')

            self.qr_code.save(
                f'ticket_{self.id}.png',
                File(buffer),
                save=False
            )

            super().save(*args, **kwargs)

    def __str__(self):
        return f"Ticket #{self.id}"