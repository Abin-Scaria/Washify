from django.db import migrations, models


def copy_existing_user_addresses(apps, schema_editor):
    Booking = apps.get_model('bookings', 'Booking')

    for booking in Booking.objects.select_related('user').all():
        address = getattr(booking.user, 'address', None) or 'Address not provided'
        booking.pickup_address = address
        booking.save(update_fields=['pickup_address'])


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0002_user_address'),
        ('bookings', '0002_add_default_services_and_washing_point'),
    ]

    operations = [
        migrations.AddField(
            model_name='booking',
            name='pickup_address',
            field=models.TextField(default='Address not provided', help_text='Customer pickup and drop-off address'),
            preserve_default=False,
        ),
        migrations.RunPython(copy_existing_user_addresses, migrations.RunPython.noop),
    ]
