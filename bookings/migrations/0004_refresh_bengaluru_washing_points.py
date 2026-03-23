from django.db import migrations


BENGALURU_WASHING_POINTS = [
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


def refresh_washing_points(apps, schema_editor):
    WashingPoint = apps.get_model('bookings', 'WashingPoint')
    Booking = apps.get_model('bookings', 'Booking')

    canonical_names = [item['name'] for item in BENGALURU_WASHING_POINTS]

    mg_road_defaults = BENGALURU_WASHING_POINTS[0]
    mg_road_branch = (
        WashingPoint.objects.filter(name='MG Road Branch').order_by('id').first()
        or WashingPoint.objects.filter(name='Washify Main Branch').order_by('id').first()
        or WashingPoint.objects.order_by('id').first()
    )

    if mg_road_branch is None:
        mg_road_branch = WashingPoint.objects.create(**mg_road_defaults)
    else:
        for field, value in mg_road_defaults.items():
            setattr(mg_road_branch, field, value)
        mg_road_branch.save()

    for data in BENGALURU_WASHING_POINTS[1:]:
        WashingPoint.objects.update_or_create(name=data['name'], defaults=data)

    valid_washing_point_ids = list(
        WashingPoint.objects.filter(name__in=canonical_names).values_list('id', flat=True)
    )

    Booking.objects.exclude(washing_point_id__in=valid_washing_point_ids).update(
        washing_point_id=mg_road_branch.id
    )

    WashingPoint.objects.exclude(id__in=valid_washing_point_ids).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0003_booking_pickup_address'),
    ]

    operations = [
        migrations.RunPython(refresh_washing_points, migrations.RunPython.noop),
    ]
