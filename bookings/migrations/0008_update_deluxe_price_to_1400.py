from django.db import migrations


def update_deluxe_price(apps, schema_editor):
    Service = apps.get_model('bookings', 'Service')
    Service.objects.filter(name='deluxe').update(price=1400.00)


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0007_washing_point_reviews'),
    ]

    operations = [
        migrations.RunPython(update_deluxe_price, migrations.RunPython.noop),
    ]
