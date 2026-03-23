from django.db import migrations


def update_service_durations(apps, schema_editor):
    Service = apps.get_model('bookings', 'Service')
    Service.objects.filter(name='basic').update(duration=30)
    Service.objects.filter(name='premium').update(duration=45)


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0011_remove_deluxe_priority'),
    ]

    operations = [
        migrations.RunPython(update_service_durations, migrations.RunPython.noop),
    ]
