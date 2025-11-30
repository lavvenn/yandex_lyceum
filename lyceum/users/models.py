__all__ = ()

import re
from sys import argv


import django.contrib.auth.models
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.timezone import now


def validate_birthday(value):
    today = now().date()
    hundred_years_ago = today.replace(year=today.year - 100)
    if value > today:
        raise ValidationError('Дата не может быть в будущем.')

    if value < hundred_years_ago:
        raise ValidationError('Дата не может быть старше чем 100 лет назад.')


class UserManager(django.contrib.auth.models.BaseUserManager):

    def normalize_email(self, email):
        if not email or '@' not in email:
            return email

        email = super().normalize_email(email)
        email = email.lower()
        local_part, domain = email.split('@')

        local_part = local_part.split('+')[0]

        if domain in ['yandex.ru', 'ya.ru']:
            domain = 'yandex.ru'
            local_part = local_part.replace('.', '-')
        elif domain == 'gmail.com':
            local_part = local_part.replace('.', '')

        local_part = re.sub(r'\+.*', '', local_part)
        return f'{local_part}@{domain}'

    def get_queryset(self):
        return super().get_queryset().select_related('profile')

    def active(self):
        return self.get_queryset().filter(is_active=True)

    def by_mail(self, email):
        return self.get_queryset().get(email=email)


class User(django.contrib.auth.models.User):

    objects = UserManager()

    def save(self, *args, **kwargs):
        self.email = User.objects.normalize_email(self.email)
        super().save(*args, **kwargs)

    class Meta:
        proxy = True
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.username


class Profile(models.Model):

    def image_path(self, filename):
        return f'uploads/{self.user.id}/{filename}'

    image_path.short_description = 'путь к фото'

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile',
    )
    birthday = models.DateField(
        blank=True,
        null=True,
        verbose_name='дата рождения',
        validators=[validate_birthday],
    )
    image = models.ImageField(
        upload_to=image_path,
        blank=True,
        verbose_name='фото профиля',
    )
    coffee_count = models.PositiveIntegerField(
        default=0,
        null=False,
        blank=False,
        verbose_name='кофейный счётчик',
    )

    attempts_count = models.PositiveIntegerField(
        default=0,
        null=False,
        blank=False,
        verbose_name='количество попыток входа',
    )

    last_attempt = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='время последней попытки входа',
    )

    class Meta:
        verbose_name = 'профили'
        verbose_name_plural = 'профиль'

    def __str__(self):
        return f'прфиль: {self.user}'


if 'makemigrations' not in argv and 'migrate' not in argv:
    User._meta.get_field('email')._unique = True
