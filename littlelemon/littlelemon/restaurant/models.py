from django.db import models

class Reservation(models.Model):
    id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100)
    reservation_date = models.DateField()
    reservation_time = models.TimeField()

    class Meta:
        unique_together = ('reservation_date', 'reservation_time')

    def __str__(self):
        return f"{self.name} - {self.reservation_time.strftime('%I %p')}"