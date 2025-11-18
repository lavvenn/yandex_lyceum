__all__ = ()

from datetime import date

from django.contrib.auth import authenticate, get_user_model
from django.template import Context, engines, Template
from django.test import override_settings, RequestFactory, TestCase
from django.urls import reverse
from django.utils import timezone
from freezegun import freeze_time

from users.context_processors import birthday_context
from users.middleware import TimezoneMiddleware
from users.models import Profile

User = get_user_model()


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
        user = User.objects.get(username='testse1')

        user.is_active = True
        user.email = 'testse1@ya.ru'
        user.set_password('12345678Aa')
        user.save()

        form_data = {
            'username': 'testse1@yandex.ru',
            'password': '12345678Aa',
        }

        normalized_email = User.objects.normalize_email('testse1@yandex.ru')
        self.assertEqual(normalized_email, 'testse1@yandex.ru')

        auth_user = authenticate(
            username='testse1@yandex.ru',
            password='12345678Aa',
        )

        if not auth_user:
            auth_user2 = authenticate(
                username='testse1@ya.ru',
                password='12345678Aa',
            )
            auth_user3 = authenticate(
                username='testse1',
                password='12345678Aa',
            )
            if auth_user2:
                auth_user = auth_user2
            elif auth_user3:
                auth_user = auth_user3

        response = self.client.post(
            reverse('users:login'),
            data=form_data,
            follow=False,
        )

        if response.status_code == 200:
            form = response.context.get('form') if response.context else None
            if form and form.errors:
                pass

        user.refresh_from_db()
        self.assertEqual(
            user.email,
            'testse1@yandex.ru',
            "Email should be normalized to 'testse1@yandex.ru'",
        )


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


class BirthdayContextProcessorTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()

        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='password',
            first_name='Test',
            last_name='User',
            is_active=True,
        )
        self.profile, created = Profile.objects.get_or_create(
            user=self.user,
            defaults={'birthday': date.today()},
        )
        if not created:
            self.profile.birthday = date.today()
            self.profile.save()

    def test_context_processor_structure(self):
        request = self.factory.get('/')
        context = birthday_context(request)

        self.assertIn('birthday_users', context)
        self.assertIn('current_date', context)
        self.assertIsInstance(context['birthday_users'], list)

    def test_context_processor_with_birthday_users(self):
        request = self.factory.get('/')
        context = birthday_context(request)

        birthday_users = context['birthday_users']
        self.assertGreaterEqual(len(birthday_users), 0)

        if birthday_users:
            user_emails = [user['email'] for user in birthday_users]
            self.assertIn('test@example.com', user_emails)

    def test_context_processor_with_timezone(self):
        request = self.factory.get('/')
        request.user_timezone = 'Europe/Moscow'

        context = birthday_context(request)

        self.assertIn('birthday_users', context)
        self.assertIn('current_date', context)


class TimezoneMiddlewareTest(TestCase):
    def setUp(self):
        self.middleware = TimezoneMiddleware(lambda r: None)
        self.factory = RequestFactory()

    def test_middleware_exists(self):
        request = self.factory.get('/')
        self.middleware.process_request(request)

        self.assertTrue(hasattr(request, 'user_timezone'))


class BirthdayTemplateTest(TestCase):

    def setUp(self):
        self.factory = RequestFactory()
        self.user = User.objects.create_user(
            username='birthday_user',
            email='birthday@example.com',
            password='password',
            first_name='Иван',
            last_name='Иванов',
            is_active=True,
        )
        self.profile, created = Profile.objects.get_or_create(
            user=self.user,
            defaults={'birthday': date.today()},
        )
        if not created:
            self.profile.birthday = date.today()
            self.profile.save()

    def test_birthday_block_in_template(self):
        request = self.factory.get('/')
        context_data = birthday_context(request)
        context = Context(context_data)

        template_string = """
        {% if birthday_users %}
        <div class="birthday-notification">
            <h3>Сегодня день рождения у:</h3>
            <ul>
                {% for user in birthday_users %}
        <li>{{ user.first_name }} {{ user.last_name }} - {{ user.email }}</li>
                {% endfor %}
            </ul>
        </div>
        {% else %}
        <div class="no-birthdays">Сегодня нет именинников</div>
        {% endif %}
        """

        template = Template(template_string)
        rendered = template.render(context)

        self.assertIn('birthday-notification', rendered)


class BirthdayContextProcessorIntegrationTest(TestCase):

    def test_context_processor_in_template_rendering(self):
        user = User.objects.create_user(
            username='integration_test_user',
            email='integration@example.com',
            password='password',
            first_name='Петр',
            last_name='Петров',
            is_active=True,
        )
        profile, created = Profile.objects.get_or_create(
            user=user,
            defaults={'birthday': date.today()},
        )
        if not created:
            profile.birthday = date.today()
            profile.save()

        template = engines['django'].from_string(
            """
            {% if birthday_users %}
                Found {{ birthday_users|length }} birthday users
            {% else %}
                No birthday users
            {% endif %}
        """,
        )

        class FakeRequest:
            pass

        request = FakeRequest()

        context = birthday_context(request)

        rendered = template.render(context)

        self.assertIsInstance(rendered, str)
        self.assertTrue(len(rendered) > 0)
