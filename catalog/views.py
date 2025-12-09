from django.shortcuts import render
from datetime import date
from .models import Country, Flight


def flight_today(request):
    today = date.today() 
    flights = Flight.objects.filter(departure=today)
    country = request.GET.get('country', '')
    destination = request.GET.get('destination', '')
    if country:
        flights = flights.filter(country_name=country)

    
    if destination:
        flights = flights.filter(destination_name=destination)

    
    context = {
        'flights': flights,
        'country': country,
        'destination': destination,
    }

    
    return render(request, 'index.html', context)


