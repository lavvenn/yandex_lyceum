__all__ = ()

from sys import argv


import django.contrib.auth.models
from django.db import models


class UserManager(django.contrib.auth.models.BaseUserManager):

    def get_queryset(self):
        return super().get_queryset().select_related('profile')

    def active(self):
        return self.get_queryset().filter(is_active=True)

    def by_mail(self, email):
        return self.get_queryset().get(email=email)


class User(django.contrib.auth.models.User):

    objects = UserManager()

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

    class Meta:
        verbose_name = 'профили'
        verbose_name_plural = 'профиль'

    def __str__(self):
        return f'прфиль: {self.user}'


if 'makemigrations' not in argv and 'migrate' not in argv:
    User._meta.get_field('email')._unique = True
