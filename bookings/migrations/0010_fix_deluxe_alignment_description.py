from django.db import migrations


def update_deluxe_description(apps, schema_editor):
    Service = apps.get_model('bookings', 'Service')
    Service.objects.filter(name='deluxe').update(
        description='Complete interior & exterior detailing with wax finish. Priority booking — get a slot even when others are full. Includes hand wash & wax, interior deep clean, leather conditioning, engine bay rinse, and alignment checking.'
    )


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0009_add_alignment_checking_to_deluxe'),
    ]

    operations = [
        migrations.RunPython(update_deluxe_description, migrations.RunPython.noop),
    ]
