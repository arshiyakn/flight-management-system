import uuid
from decimal import Decimal

from django.db import migrations, models


def mark_existing_bookings_paid(apps, schema_editor):
    Booking = apps.get_model('reservation', 'Booking')
    for booking in Booking.objects.select_related('flight').all():
        booking.total_amount = booking.flight.price * booking.seats_booked
        booking.payment_status = 'paid'
        booking.payment_reference = uuid.uuid4()
        booking.save(update_fields=['total_amount', 'payment_status', 'payment_reference'])


class Migration(migrations.Migration):

    dependencies = [
        ('reservation', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='flight',
            name='price',
            field=models.DecimalField(decimal_places=2, default=Decimal('199.99'), max_digits=10),
        ),
        migrations.AddField(
            model_name='booking',
            name='total_amount',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=10),
        ),
        migrations.AddField(
            model_name='booking',
            name='payment_status',
            field=models.CharField(
                choices=[('pending', 'Pending'), ('paid', 'Paid')],
                default='pending',
                max_length=10,
            ),
        ),
        migrations.AddField(
            model_name='booking',
            name='payment_reference',
            field=models.UUIDField(editable=False, null=True),
        ),
        migrations.RunPython(mark_existing_bookings_paid, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='booking',
            name='payment_reference',
            field=models.UUIDField(default=uuid.uuid4, editable=False, unique=True),
        ),
    ]
