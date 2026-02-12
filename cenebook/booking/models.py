from django.db import models
from django.contrib.auth.models import User


class Movie(models.Model):
    name = models.CharField(max_length=100)
    duration = models.IntegerField()
    language = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Show(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    show_time = models.TimeField(null=True, blank=True)
    seats_booked = models.IntegerField(default=0)
    available_seats = models.IntegerField(default=80)

    def __str__(self):
        return f"{self.movie.name} - {self.show_time}"


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    show = models.ForeignKey(Show, on_delete=models.CASCADE)
    booking_time = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - {self.show}"
    
    