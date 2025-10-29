__all__ = ()


from django.core.validators import (
    MaxValueValidator,
    MinValueValidator,
)
from django.db import models
from django.utils.safestring import mark_safe
from django.utils.timezone import now
from django_ckeditor_5.fields import CKEditor5Field
from sorl.thumbnail import get_thumbnail


from catalog.validators import ValidateMustContain
from core.models import BaseModel, NormalizedNameMixin


class ItemManager(models.Manager):
    def published(self):
        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(category__is_published=True)
            .select_related('category')
            .select_related('main_image')
            .prefetch_related(
                models.Prefetch(
                    'tags',
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only(
                'pk',
                'name',
                'category__name',
                'text',
                'main_image__image',
                'tags',
            )
        )

    def on_main(self):
        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(is_on_main=True)
            .filter(category__is_published=True)
            .select_related('category')
            .select_related('main_image')
            .prefetch_related(
                models.Prefetch(
                    'tags',
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only(
                'pk',
                'name',
                'category__name',
                'text',
                'main_image__image',
                'tags',
            )
        )


class Tag(NormalizedNameMixin, BaseModel):
    slug = models.SlugField(
        'слаг',
        help_text='только цифры, буквы латиницы и символы - и _'
        ', Максимальная длина - 200 символов',
        unique=True,
    )

    normalized_name = models.CharField(
        max_length=200,
        unique=True,
        editable=False,
    )

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'тег'
        verbose_name_plural = 'теги'


class Category(NormalizedNameMixin, BaseModel):
    slug = models.SlugField(
        'слаг',
        help_text='только цифры, буквы латиницы и символы - и _'
        ', Максимальная длина - 200 символов',
        unique=True,
    )

    weight = models.IntegerField(
        'Вес',
        validators=[MaxValueValidator(32767), MinValueValidator(1)],
        default=100,
    )

    normalized_name = models.CharField(
        max_length=200,
        unique=True,
        editable=False,
    )

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'


class Item(BaseModel):

    objects = ItemManager()

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='создано',
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name='обновлено')

    text = CKEditor5Field(
        'Текст',
        validators=[
            ValidateMustContain(
                'превосходно',
                'роскошно',
            ),
        ],
        help_text='Обязательно содержится слово превосходно или роскошно',
    )

    is_on_main = models.BooleanField('на главной', default=False)

    category = models.ForeignKey(
        verbose_name='категория',
        to=Category,
        on_delete=models.CASCADE,
        related_name='items',
        related_query_name='item',
    )

    tags = models.ManyToManyField(
        Tag,
        verbose_name='теги',
        related_name='items',
        related_query_name='item_tag',
    )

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
        return None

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

    def save(self, *args, **kwargs):
        if not self.pk:  # если новый объект
            self.created_at = now()
        self.updated_at = now()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'товар'
        verbose_name_plural = 'товары'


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
