from datetime import timedelta
from decimal import Decimal

from django.db import migrations
from django.utils import timezone


SAMPLE_FLIGHTS = [
    ('QF201', 'Delhi', 'Mumbai', 2, 2, Decimal('145.00'), 180),
    ('QF305', 'Mumbai', 'Bengaluru', 3, 2, Decimal('129.50'), 165),
    ('QF410', 'Hyderabad', 'Chennai', 4, 1, Decimal('98.00'), 95),
    ('QF522', 'Chennai', 'Kolkata', 5, 2, Decimal('175.00'), 150),
    ('QF618', 'Bengaluru', 'Goa', 6, 1, Decimal('112.00'), 75),
    ('QF729', 'Pune', 'Delhi', 7, 2, Decimal('158.75'), 140),
]


def add_sample_flights(apps, schema_editor):
    Flight = apps.get_model('reservation', 'Flight')
    now = timezone.now()
    for flight_number, origin, destination, days, duration, price, seats in SAMPLE_FLIGHTS:
        if Flight.objects.filter(flight_number=flight_number).exists():
            continue
        departure = now + timedelta(days=days)
        Flight.objects.create(
            flight_number=flight_number,
            origin=origin,
            destination=destination,
            departure_time=departure,
            arrival_time=departure + timedelta(hours=duration),
            total_seats=seats,
            available_seats=seats,
            price=price,
        )


class Migration(migrations.Migration):

    dependencies = [
        ('reservation', '0002_flight_price_and_booking_payment'),
    ]

    operations = [
        migrations.RunPython(add_sample_flights, migrations.RunPython.noop),
    ]
