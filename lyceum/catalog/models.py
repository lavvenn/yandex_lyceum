from django.core.validators import (
    MaxLengthValidator,
    MaxValueValidator,
    MinValueValidator,
    RegexValidator,
)
from django.db import models
from django.utils.safestring import mark_safe
from sorl.thumbnail import get_thumbnail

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

    main_image = models.OneToOneField(
        'MainImage',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='main_image_for_item',
        editable=False,
    )

    def get_image_300x300(self):
        if self.main_image:
            return get_thumbnail(
                self.main_image.image,
                '300x300',
                crop='center',
            )

    def image_tmb(self):
        if self.main_image:
            thumb = self.get_image_300x300()
            if thumb:
                return mark_safe(
                    f'<img src="{thumb.url}" width="50" height="50" />',
                )
        return 'нет изображения'

    image_tmb.short_description = 'превью'
    image_tmb.allow_tags = True

    class Meta:
        verbose_name = 'товар'
        verbose_name_plural = 'товары'

    def __str__(self):
        return self.name[:15]


class MainImage(models.Model):
    item = models.ForeignKey(
        Item,
        related_name='mainimage_items',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    image = models.ImageField(
        upload_to='main/%Y/%m/%d/',
        verbose_name='главное Изображение',
    )

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.item and self.item.main_image != self:
            self.item.main_image = self
            self.item.save(update_fields=['main_image'])

    class Meta:
        verbose_name = 'главное изображение'
        verbose_name_plural = 'главные изображения'

    def __str__(self):
        return f"Image for {self.item.name if self.item else 'None'}"


class Images(models.Model):
    item = models.ForeignKey(
        Item,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image = models.ImageField(
        upload_to='images/%Y/%m/%d/',
        verbose_name='Изображения',
    )

    class Meta:
        verbose_name = 'изображение'
        verbose_name_plural = 'изображения'


__all__ = ['Tag', 'Category', 'Item']
