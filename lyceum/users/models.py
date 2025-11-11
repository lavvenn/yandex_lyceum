__all__ = ()


from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.db import models


class User(User):
    class Meta:
        proxy = True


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
    coffee_count = models.IntegerField(
        default=0,
        null=False,
        blank=False,
        verbose_name='кофейный счётчик',
        validators=[MinValueValidator(0)],
    )

    class Meta:
        verbose_name = 'профили'
        verbose_name_plural = 'профиль'

    def __str__(self):
        return f'прфиль: {self.user}'
