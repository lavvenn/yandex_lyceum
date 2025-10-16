from django.core.validators import (
    MaxLengthValidator,
    MaxValueValidator,
    MinValueValidator,
    RegexValidator,
)
from django.db import models

from catalog.validators import ValidateMustContain
from core.models import BaseModel


class BaseModelSlug(BaseModel):

    slug = models.SlugField(
        'слаг',
        validators=[
            MaxLengthValidator(200, 'Максимальная длина - 200 символов'),
            RegexValidator(
                r'^[A-Za-z0-9_-]+$',
                'только цифры, буквы латиницы и символы - и _',
            ),
        ],
        help_text='только цифры, буквы латиницы и символы - и _'
        ', Максимальная длина - 200 символов',
        unique=True,
    )

    class Meta:
        abstract = True


class Tag(BaseModelSlug):

    class Meta:
        verbose_name = 'тег'
        verbose_name_plural = 'теги'

    def __str__(self):
        return self.name[:15]


class Category(BaseModelSlug):

    weight = models.IntegerField(
        'Вес',
        validators=[MaxValueValidator(32767), MinValueValidator(1)],
        default=100,
    )

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'

    def __str__(self):
        return self.name[:15]


class Item(BaseModel):

    text = models.TextField(
        'Текст',
        validators=[
            ValidateMustContain(
                'превосходно',
                'роскошно',
            ),
        ],
        help_text='Обязательно содержится слово превосходно или роскошно',
    )

    category = models.ForeignKey(
        verbose_name='категория',
        to=Category,
        on_delete=models.CASCADE,
    )

    tags = models.ManyToManyField(Tag, verbose_name='теги')

    class Meta:
        verbose_name = 'товар'
        verbose_name_plural = 'товары'

    def __str__(self):
        return self.name[:15]
