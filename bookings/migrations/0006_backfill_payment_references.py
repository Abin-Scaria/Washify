from django.db import migrations


def backfill_payment_references(apps, schema_editor):
    Booking = apps.get_model('bookings', 'Booking')

    for booking in Booking.objects.filter(payment_reference__isnull=True):
        car_suffix = (booking.car_number or '0000')[-4:]
        booking.payment_reference = f"PAY-{booking.user_id}-{booking.service_id}-{car_suffix}".upper()
        booking.save(update_fields=['payment_reference'])


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0005_payment_fields_and_service_prices'),
    ]

    operations = [
        migrations.RunPython(backfill_payment_references, migrations.RunPython.noop),
    ]
