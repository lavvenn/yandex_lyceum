from django.db import models

from catalog.validators import luxurious_excellent_validator


class Item(models.Model):
    name = models.TextField('название', max_length=150)

    text = models.TextField(
        'Текст',
        validators=[
            luxurious_excellent_validator,
        ],
        help_text='Обязательно содержится слово превосходно или роскошно',
    )

    is_published = models.BooleanField('опубликовано', default=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товары'

    def __str__(self):
        return self.name[:15]
