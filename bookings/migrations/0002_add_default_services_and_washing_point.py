# Generated manually - adds default Services and WashingPoints for booking

from django.db import migrations


def create_services_and_washing_point(apps, schema_editor):
    Service = apps.get_model('bookings', 'Service')
    WashingPoint = apps.get_model('bookings', 'WashingPoint')

    services_data = [
        {
            'name': 'basic',
            'description': 'Quick exterior wash with hand dry and tire shine. Includes exterior hand wash, tire shine, window cleaning, and hand dry.',
            'price': 400.00,
            'duration': 30,
            'is_priority': False,
        },
        {
            'name': 'premium',
            'description': 'Deep interior vacuum, wipe down, and freshener. Includes full vacuum, dashboard wipe, seat cleaning, and air freshener.',
            'price': 800.00,
            'duration': 45,
            'is_priority': False,
        },
        {
            'name': 'deluxe',
            'description': 'Complete interior & exterior detailing with wax finish. Priority booking - get a slot even when others are full. Includes hand wash & wax, interior deep clean, leather conditioning, engine bay rinse, and alignment checking.',
            'price': 1400.00,
            'duration': 90,
            'is_priority': True,
        },
    ]
    for data in services_data:
        Service.objects.get_or_create(name=data['name'], defaults=data)

    washing_points_data = [
        {
            'name': 'MG Road Branch',
            'address': '22, Church Street, MG Road, Bengaluru, Karnataka 560001',
            'phone': '9876543210',
            'capacity': 12,
            'is_active': True,
        },
        {
            'name': 'Indiranagar Branch',
            'address': '145, 100 Feet Road, Indiranagar, Bengaluru, Karnataka 560038',
            'phone': '9876543211',
            'capacity': 10,
            'is_active': True,
        },
        {
            'name': 'Koramangala Branch',
            'address': '78, 5th Block, Koramangala, Bengaluru, Karnataka 560095',
            'phone': '9876543212',
            'capacity': 15,
            'is_active': True,
        },
        {
            'name': 'Whitefield Branch',
            'address': '31, ITPL Main Road, Whitefield, Bengaluru, Karnataka 560066',
            'phone': '9876543213',
            'capacity': 14,
            'is_active': True,
        },
        {
            'name': 'Jayanagar Branch',
            'address': '54, 11th Main Road, Jayanagar 4th Block, Bengaluru, Karnataka 560011',
            'phone': '9876543214',
            'capacity': 9,
            'is_active': True,
        },
        {
            'name': 'HSR Layout Branch',
            'address': '19, 27th Main, HSR Layout Sector 1, Bengaluru, Karnataka 560102',
            'phone': '9876543215',
            'capacity': 11,
            'is_active': True,
        },
        {
            'name': 'Rajajinagar Branch',
            'address': '88, Dr. Rajkumar Road, Rajajinagar, Bengaluru, Karnataka 560010',
            'phone': '9876543216',
            'capacity': 13,
            'is_active': True,
        },
    ]

    if not WashingPoint.objects.exists():
        for data in washing_points_data:
            WashingPoint.objects.create(**data)


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_services_and_washing_point, noop_reverse),
    ]
