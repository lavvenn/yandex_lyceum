__all__ = ()

from django.db import models
from django.utils.translation import gettext_lazy as _

from catalog.models import Item
from users.models import User


class Rating(models.Model):
    class RatingChoices(models.IntegerChoices):
        HATRED = 1, _('Ненависть')
        DISLIKE = 2, _('Неприязнь')
        NEUTRAL = 3, _('Нейтрально')
        ADORE = 4, _('Обожание')
        LOVE = 5, _('Любовь')

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='ratings',
    )
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE,
        related_name='ratings',
    )
    value = models.PositiveSmallIntegerField(
        choices=RatingChoices.choices,
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('создано'),
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='создано',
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
