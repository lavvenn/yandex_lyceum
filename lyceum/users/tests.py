__all__ = ()

from django.test import override_settings, TestCase
from django.urls import reverse
from django.utils import timezone
from freezegun import freeze_time


from users.models import User


class TestUserRegister(TestCase):
    def test_user_creation(self):
        form_data = {
            'username': 'testse1',
            'password1': '12345678Aa',
            'password2': '12345678Aa',
        }
        self.client.post(
            reverse('users:signup'),
            data=form_data,
        )
        self.assertEqual(User.objects.count(), 1)

    @override_settings(DEFAULT_USER_IS_ACTIVE=False)
    def test_activation(self):
        form_data = {
            'username': 'testse2',
            'password1': '12345678Aa',
            'password2': '12345678Aa',
        }
        self.client.post(
            reverse('users:signup'),
            data=form_data,
        )
        self.assertFalse(User.objects.filter(is_active=True))
        self.client.get(
            reverse(
                'users:activate_user',
                kwargs={'username': form_data['username']},
            ),
        )
        self.assertTrue(User.objects.filter(is_active=True))

    @override_settings(DEFAULT_USER_IS_ACTIVE=False)
    @freeze_time('2025-01-01 12:00:00')
    def test_after12_activation(self):
        form_data = {
            'username': 'testse3',
            'password1': '12345678Aa',
            'password2': '12345678Aa',
        }
        self.client.post(
            reverse('users:signup'),
            data=form_data,
        )
        self.assertFalse(User.objects.filter(is_active=True))

        with freeze_time('2025-04-01 00:00:00'):
            self.client.get(
                reverse(
                    'users:activate_user',
                    kwargs={'username': form_data['username']},
                ),
            )
            self.assertFalse(User.objects.filter(is_active=True))


class TestUserLogIn(TestCase):
    @override_settings(DEFAULT_USER_IS_ACTIVE=True)
    def setUp(self):
        form_data_signup = {
            'username': 'testse1',
            'password1': '12345678Aa',
            'password2': '12345678Aa',
        }
        self.client.post(
            reverse('users:signup'),
            data=form_data_signup,
            follow=True,
        )

        form_data_login = {
            'username': 'testse1',
            'password': '12345678Aa',
        }

        self.client.post(
            reverse('users:login'),
            data=form_data_login,
            follow=True,
        )

    @override_settings(DEFAULT_USER_IS_ACTIVE=True)
    def test_login(self):
        form_data = {
            'username': 'testse1',
            'password': '12345678Aa',
        }
        response = self.client.post(
            reverse('users:login'),
            data=form_data,
            follow=True,
        )
        self.assertRedirects(
            response,
            reverse('users:profile'),
            fetch_redirect_response=False,
        )

    @override_settings(DEFAULT_USER_IS_ACTIVE=True)
    def test_login_with_email(self):

        user = User.objects.get(
            username='testse1',
        )
        user.email = 'testse1@example.com'
        user.save()

        form_data = {
            'username': 'testse1@example.com',
            'password': '12345678Aa',
        }
        response = self.client.post(
            reverse('users:login'),
            data=form_data,
            follow=True,
        )
        self.assertRedirects(response, reverse('users:profile'))

    @override_settings(DEFAULT_USER_IS_ACTIVE=True)
    def test_email_normalization(self):

        user = User.objects.get(
            username='testse1',
        )
        user.email = 'testse1@ya.ru'
        user.save()

        form_data = {
            'username': 'testse1@yandex.ru',
            'password': '12345678Aa',
        }
        response = self.client.post(
            reverse('users:login'),
            data=form_data,
            follow=True,
        )
        self.assertRedirects(response, reverse('users:profile'))
        self.assertEqual(User.objects.get().email, 'testse1@yandex.ru')


@override_settings(MAX_AUTH_ATTEMPTS=3, DEFAULT_USER_IS_ACTIVE=True)
class TestUserLockActivation(TestCase):
    def setUp(self):
        form_data_signup = {
            'username': 'testse1',
            'password1': '12345678Aa',
            'password2': '12345678Aa',
        }
        self.client.post(
            reverse('users:signup'),
            data=form_data_signup,
            follow=True,
        )
        self.user = User.objects.get(username='testse1')

        self.user.refresh_from_db()
        self.user.profile.refresh_from_db()

    @freeze_time('2025-01-01 12:00:00')
    def simulate_failed_logins(self):
        self.user.attempts_count = 3
        self.user.is_active = False
        self.user.profile.last_attempt = timezone.now()
        self.user.save()
        self.user.profile.save()

    @freeze_time('2025-01-01 12:00:00')
    def test_user_block_and_activation_within_week(self):
        self.simulate_failed_logins()
        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)

        response = self.client.get(
            reverse(
                'users:activate_user_after_fail_attempts',
                kwargs={'username': self.user.username},
            ),
        )
        self.user.refresh_from_db()
        self.assertTrue(self.user.is_active)
        self.assertContains(response, 'успешно активирован')

    @freeze_time('2026-02-10 12:00:00')
    def test_activation_link_expired(self):
        self.simulate_failed_logins()
        response = self.client.get(
            reverse(
                'users:activate_user_after_fail_attempts',
                kwargs={'username': self.user.username},
            ),
        )
        self.user.refresh_from_db()
        self.assertFalse(self.user.is_active)
        self.assertContains(response, 'Срок активации истёк')
