from decimal import Decimal

from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Booking, Hostel, RoomType, StudentProfile


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend', SECURE_SSL_REDIRECT=False)
class SmokeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.hostel = Hostel.objects.create(
            name='Test Hostel', location='Juja', main_image='media/main/1.jpeg', total_rooms=Decimal('10'),
        )
        RoomType.objects.create(hostel=cls.hostel, room_name='single', price_per_semester=20000, available_rooms=3)
        cls.user = User.objects.create_user('a@example.com', 'a@example.com', 'S3cure-pass-123')

    def test_public_pages(self):
        for name in ['index', 'about', 'contact', 'login', 'register']:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)
        self.assertEqual(self.client.get(reverse('hostel_details', args=[self.hostel.id])).status_code, 200)

    def test_logged_in_pages(self):
        self.client.force_login(self.user)
        for url in [reverse('home'), reverse('hostels_list'), reverse('update_profile'),
                    reverse('booking_success'), reverse('create_booking', args=[self.hostel.id])]:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_login_by_email(self):
        resp = self.client.post(reverse('login'), {'email': 'a@example.com', 'password': 'S3cure-pass-123'})
        self.assertRedirects(resp, reverse('home'))

    def test_register_and_verify(self):
        resp = self.client.post(reverse('register'), {
            'email': 'New@Example.com', 'contact_number': '0700000000',
            'password1': 'An0ther-pass-456', 'password2': 'An0ther-pass-456',
        })
        user = User.objects.get(email='new@example.com')
        self.assertRedirects(resp, f'/verification/?user_id={user.pk}')
        self.assertEqual(len(mail.outbox), 1)
        code = StudentProfile.objects.get(user=user).verification_code
        self.assertIn(code, mail.outbox[0].body)
        url = f'/verification/?user_id={user.pk}'
        self.client.post(url, {'verification_code': '000000' if code != '000000' else '111111'})
        self.assertFalse(StudentProfile.objects.get(user=user).is_verified)
        self.assertRedirects(self.client.post(url, {'verification_code': code}), reverse('home'))
        self.assertTrue(StudentProfile.objects.get(user=user).is_verified)

    def test_duplicate_email_rejected(self):
        resp = self.client.post(reverse('register'), {
            'email': 'a@example.com', 'password1': 'An0ther-pass-456', 'password2': 'An0ther-pass-456',
        })
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(User.objects.filter(email='a@example.com').count(), 1)

    def test_contact_form(self):
        resp = self.client.post(reverse('contact'), {
            'name': 'N', 'email': 'n@example.com', 'subject': 'Hi', 'message': 'Hello',
        })
        self.assertRedirects(resp, reverse('contact'))
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(self.client.post(reverse('contact'), {'email': 'bad'}).status_code, 400)

    def test_create_booking_and_admin(self):
        self.client.force_login(self.user)
        resp = self.client.post(reverse('create_booking', args=[self.hostel.id]), {
            'full_name': 'Jane', 'admission_number': 'A1', 'email': 'j@example.com', 'semester': 'Jan',
            'emergency_name': 'M', 'emergency_phone': '0711', 'emergency_relationship': 'Mother',
            'room_type': 'Single', 'terms_and_conditions': 'on',
        })
        self.assertRedirects(resp, reverse('booking_success'))
        booking = Booking.objects.get()
        booking.verified = True
        booking.save()
        self.assertEqual(len(mail.outbox), 1)

        admin = User.objects.create_superuser('admin', 'admin@example.com', 'x')
        self.client.force_login(admin)
        self.assertEqual(self.client.get('/admin/hostels/booking/').status_code, 200)
        self.assertEqual(self.client.get(f'/admin/hostels/booking/{booking.pk}/change/').status_code, 200)
