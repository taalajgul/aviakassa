from django.contrib import admin

# Register your models here.
from .models import Flight, Country
admin.site.register(Country)
admin.site.register(Flight)
