from django.db import models



class Country(models.Model):
    name = models.CharField(max_length=100)
    flag_url = models.URLField(blank=True)

    def __str__(self):
        return self.name

class Flight(models.Model):
    departure = models.DateTimeField()  
    country = models.ForeignKey(Country, related_name='departures', on_delete=models.CASCADE)
    destination = models.ForeignKey(Country, related_name='arrivals', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.country} → {self.destination} at {self.departure}"

