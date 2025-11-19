__all__ = ()

from django.db import models

from catalog.models import Item
from users.models import User


class Rating(models.Model):
    RATING_CHOICES = [
        (1, 'Ненависть'),
        (2, 'Неприязнь'),
        (3, 'Нейтрально'),
        (4, 'Обожание'),
        (5, 'Любовь'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='ratings',
    )
    value = models.PositiveSmallIntegerField(
        choices=RATING_CHOICES,
        null=True,
        blank=True,
    )

    class Meta:

        constraints = (
            models.UniqueConstraint(
                fields=('user', 'item'),
                name='unique_rating',
            ),
        )
