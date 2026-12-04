from django.db import models
from django.contrib.auth.models import User

class Flight(models.Model):
    flight_no = models.CharField(max_length=20)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    travel_date = models.DateField()
    seats_available = models.IntegerField()
    price = models.FloatField()

    def __str__(self):
        return self.flight_no


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    flight = models.ForeignKey(Flight, on_delete=models.CASCADE)
    seats = models.IntegerField()
    total_price = models.FloatField()
    booking_date = models.DateTimeField(auto_now_add=True)