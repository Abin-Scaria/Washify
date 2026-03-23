from django.db import migrations


def remove_deluxe_priority(apps, schema_editor):
    Service = apps.get_model('bookings', 'Service')
    Booking = apps.get_model('bookings', 'Booking')

    Service.objects.filter(name='deluxe').update(
        description=(
            'Complete interior & exterior detailing with wax finish. '
            'Includes hand wash & wax, interior deep clean, leather conditioning, '
            'engine bay rinse, and alignment checking.'
        ),
        is_priority=False,
    )
    Booking.objects.filter(service__name='deluxe').update(is_priority=False)


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0010_fix_deluxe_alignment_description'),
    ]

    operations = [
        migrations.RunPython(remove_deluxe_priority, migrations.RunPython.noop),
    ]
