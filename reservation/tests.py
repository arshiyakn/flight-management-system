from datetime import timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone

from .models import Booking, Flight


class FlightBookingFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='traveler', password='safe-password-123')
        departure = timezone.now() + timedelta(days=10)
        self.flight = Flight.objects.create(
            flight_number='TST101',
            origin='Delhi',
            destination='Mumbai',
            departure_time=departure,
            arrival_time=departure + timedelta(hours=2),
            total_seats=3,
            price=Decimal('120.00'),
        )

    def test_available_flights_show_price_and_book_button(self):
        response = self.client.get('/')

        self.assertContains(response, 'TST101')
        self.assertContains(response, 'Book Now')
        self.assertContains(response, '₹120.00')

    def test_registration_creates_account(self):
        response = self.client.post('/register/', {
            'username': 'newtraveler',
            'email': 'new@example.com',
            'password1': 'Strong-password-923!',
            'password2': 'Strong-password-923!',
        })

        self.assertRedirects(response, '/login/')
        self.assertTrue(User.objects.filter(username='newtraveler').exists())

    def test_booking_requires_login_and_returns_to_booking_after_login(self):
        response = self.client.get(f'/book/{self.flight.pk}/')
        self.assertRedirects(response, f'/login/?next=/book/{self.flight.pk}/')

        response = self.client.post('/login/', {
            'username': 'traveler',
            'password': 'safe-password-123',
            'next': f'/book/{self.flight.pk}/',
        })
        self.assertRedirects(response, f'/book/{self.flight.pk}/')

    def test_payment_creates_receipt_and_reduces_available_seats(self):
        self.client.force_login(self.user)
        checkout = self.client.post(f'/book/{self.flight.pk}/', {'seats': '2'})

        self.assertEqual(checkout.status_code, 200)
        self.assertContains(checkout, 'Confirm demo payment')
        self.assertEqual(Booking.objects.count(), 0)
        self.flight.refresh_from_db()
        self.assertEqual(self.flight.available_seats, 3)

        response = self.client.post(f'/book/{self.flight.pk}/pay/', {'seats': '2'})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Booking confirmed')
        booking = Booking.objects.get(user=self.user, flight=self.flight)
        self.assertEqual(booking.seats_booked, 2)
        self.assertEqual(booking.total_amount, Decimal('240.00'))
        self.assertEqual(booking.payment_status, Booking.PaymentStatus.PAID)
        self.assertTrue(booking.payment_reference)
        self.flight.refresh_from_db()
        self.assertEqual(self.flight.available_seats, 1)

        bookings_response = self.client.get('/bookings/')
        self.assertContains(bookings_response, str(booking.payment_reference))
        self.assertContains(bookings_response, '₹240.00')

    def test_invalid_or_unavailable_seat_count_does_not_create_booking(self):
        self.client.force_login(self.user)

        invalid_response = self.client.post(f'/book/{self.flight.pk}/', {'seats': 'not-a-number'})
        self.assertEqual(invalid_response.status_code, 200)
        self.assertEqual(Booking.objects.count(), 0)

        unavailable_response = self.client.post(f'/book/{self.flight.pk}/pay/', {'seats': '4'})
        self.assertRedirects(unavailable_response, f'/flight/{self.flight.pk}/')
        self.assertEqual(Booking.objects.count(), 0)
