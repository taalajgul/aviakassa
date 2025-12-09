from django.shortcuts import render
from datetime import date
from .models import Country, Flight

def flight_today(request):
    today = date.today()

    # фильтруем по сегодняшней дате
    flights = Flight.objects.filter(departure__date=today)
    country_list = Country.objects.all()

    country = request.GET.get('country', '')
    destination = request.GET.get('destination', '')

    if country:
        flights = flights.filter(country__name__icontains=country)

    if destination:
        flights = flights.filter(destination__name__icontains=destination)

    context = {
        'flights': flights,
        'country': country,
        'destination': destination,
    }

    return render(request, 'index.html', context)


