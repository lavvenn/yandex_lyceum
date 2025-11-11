__all__ = ()

from django.contrib.auth.models import User
from django.db import models


class User(User):
    class Meta:
        proxy = True


class Profile(models.Model):

    def image_path(self, filename):
        return f'uploads/{self.user.id}/{filename}'

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='user_profile',
    )
    birthday = models.DateField(blank=True, null=True)
    image = models.ImageField(upload_to=image_path, blank=True)
    coffee_count = models.IntegerField(default=0, null=False, blank=False)
