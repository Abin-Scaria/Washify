from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings


class Migration(migrations.Migration):

    dependencies = [
        ('bookings', '0006_backfill_payment_references'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='WashingPointReview',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('rating', models.PositiveSmallIntegerField()),
                ('review', models.TextField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='washing_point_reviews', to=settings.AUTH_USER_MODEL)),
                ('washing_point', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='reviews', to='bookings.washingpoint')),
            ],
            options={
                'db_table': 'washing_point_reviews',
                'ordering': ['-updated_at'],
            },
        ),
        migrations.AddConstraint(
            model_name='washingpointreview',
            constraint=models.UniqueConstraint(fields=('user', 'washing_point'), name='unique_user_washing_point_review'),
        ),
    ]
