# Generated manually - adds default Services and WashingPoint for booking

from django.db import migrations


def create_services_and_washing_point(apps, schema_editor):
    Service = apps.get_model('bookings', 'Service')
    WashingPoint = apps.get_model('bookings', 'WashingPoint')

    # Create services if they don't exist
    services_data = [
        {
            'name': 'basic',
            'description': 'Quick exterior wash with hand dry and tire shine. Includes exterior hand wash, tire shine, window cleaning, and hand dry.',
            'price': 15.00,
            'duration': 20,
            'is_priority': False,
        },
        {
            'name': 'premium',
            'description': 'Deep interior vacuum, wipe down, and freshener. Includes full vacuum, dashboard wipe, seat cleaning, and air freshener.',
            'price': 30.00,
            'duration': 40,
            'is_priority': False,
        },
        {
            'name': 'deluxe',
            'description': 'Complete interior & exterior detailing with wax finish. Priority booking — get a slot even when others are full. Includes hand wash & wax, interior deep clean, leather conditioning, and engine bay rinse.',
            'price': 60.00,
            'duration': 90,
            'is_priority': True,
        },
    ]
    for data in services_data:
        Service.objects.get_or_create(name=data['name'], defaults=data)

    # Create default washing point if none exists
    if not WashingPoint.objects.exists():
        WashingPoint.objects.create(
            name='Washify Main Branch',
            address='123 Car Care Avenue, City Center',
            phone='+91 9876543210',
            capacity=20,
            is_active=True,
        )


def noop_reverse(apps, schema_editor):
    """Reverse is a no-op so existing bookings are not broken."""
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_services_and_washing_point, noop_reverse),
    ]
