from django.db import migrations, models


def update_service_prices(apps, schema_editor):
    Service = apps.get_model('bookings', 'Service')
    updated_prices = {
        'basic': 400.00,
        'premium': 800.00,
        'deluxe': 1400.00,
    }

    for service in Service.objects.all():
        if service.name in updated_prices:
            service.price = updated_prices[service.name]
            service.save(update_fields=['price'])


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0004_refresh_bengaluru_washing_points'),
    ]

    operations = [
        migrations.AddField(
            model_name='booking',
            name='payment_reference',
            field=models.CharField(blank=True, max_length=50, null=True),
        ),
        migrations.AddField(
            model_name='booking',
            name='payment_status',
            field=models.CharField(choices=[('pending', 'Pending'), ('paid', 'Paid')], default='pending', max_length=20),
        ),
        migrations.RunPython(update_service_prices, migrations.RunPython.noop),
    ]
