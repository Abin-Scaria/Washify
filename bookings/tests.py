from datetime import date, time

from django.test import TestCase
from django.urls import reverse

from accounts.models import User

from .models import Booking, Service, WashingPoint, WashingPointReview


class PaymentGatewayTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='customer1',
            password='testpass123',
            role='customer',
            phone='9999999999',
            address='Bengaluru address',
        )
        self.service = Service.objects.get(name='basic')
        self.washing_point = WashingPoint.objects.get(name='MG Road Branch')
        self.booking = Booking.objects.create(
            user=self.user,
            service=self.service,
            washing_point=self.washing_point,
            car_model='Honda City',
            car_number='KA01AB1234',
            pickup_address='Bengaluru address',
            booking_date=date(2026, 3, 25),
            booking_time=time(10, 0),
        )

    def test_payment_gateway_shows_gst_breakdown(self):
        self.client.login(username='customer1', password='testpass123')
        response = self.client.get(reverse('payment_gateway', args=[self.booking.id]))

        self.assertContains(response, 'Payment Details')
        self.assertContains(response, 'GST (18%)')
        self.assertContains(response, '400.00')
        self.assertContains(response, self.booking.payment_reference)

    def test_payment_completion_marks_booking_paid(self):
        self.client.login(username='customer1', password='testpass123')
        response = self.client.post(reverse('payment_gateway', args=[self.booking.id]))

        self.booking.refresh_from_db()
        self.assertEqual(self.booking.payment_status, 'paid')
        self.assertRedirects(response, reverse('my_bookings'))


class WashingPointReviewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='reviewer',
            password='testpass123',
            role='customer',
            phone='9999999998',
            address='Bengaluru address',
        )
        self.other_user = User.objects.create_user(
            username='nohistory',
            password='testpass123',
            role='customer',
            phone='9999999997',
            address='Other address',
        )
        self.service = Service.objects.get(name='basic')
        self.washing_point = WashingPoint.objects.get(name='MG Road Branch')
        Booking.objects.create(
            user=self.user,
            service=self.service,
            washing_point=self.washing_point,
            car_model='Honda City',
            car_number='KA01AA1111',
            pickup_address='Bengaluru address',
            booking_date=date(2026, 3, 25),
            booking_time=time(10, 0),
            status='completed',
            payment_status='paid',
        )

    def test_customer_with_completed_booking_can_submit_review(self):
        self.client.login(username='reviewer', password='testpass123')
        response = self.client.post(
            reverse('washing_point_reviews', args=[self.washing_point.id]),
            {'rating': '5', 'review': 'Great pickup and washing service.'}
        )

        self.assertRedirects(response, reverse('washing_point_reviews', args=[self.washing_point.id]))
        self.assertTrue(
            WashingPointReview.objects.filter(
                user=self.user,
                washing_point=self.washing_point,
                rating=5
            ).exists()
        )

    def test_customer_without_completed_booking_cannot_submit_review(self):
        self.client.login(username='nohistory', password='testpass123')
        response = self.client.post(
            reverse('washing_point_reviews', args=[self.washing_point.id]),
            {'rating': '4', 'review': 'Should not be allowed.'}
        )

        self.assertRedirects(response, reverse('washing_point_reviews', args=[self.washing_point.id]))
        self.assertFalse(
            WashingPointReview.objects.filter(user=self.other_user, washing_point=self.washing_point).exists()
        )

    def test_customer_cannot_update_review_after_submitting_once(self):
        WashingPointReview.objects.create(
            user=self.user,
            washing_point=self.washing_point,
            rating=5,
            review='Original review',
        )
        self.client.login(username='reviewer', password='testpass123')
        response = self.client.post(
            reverse('washing_point_reviews', args=[self.washing_point.id]),
            {'rating': '1', 'review': 'Changed review'}
        )

        self.assertRedirects(response, reverse('washing_point_reviews', args=[self.washing_point.id]))
        review = WashingPointReview.objects.get(user=self.user, washing_point=self.washing_point)
        self.assertEqual(review.rating, 5)
        self.assertEqual(review.review, 'Original review')
