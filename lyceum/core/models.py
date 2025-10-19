import re

from django.core.validators import (
    MaxLengthValidator,
    RegexValidator,
)
from django.db import models
from django.forms import ValidationError


def normalize_name(name: str) -> str:
    normalize_dict = {
        'a': 'а',
        'e': 'е',
        'ё': 'е',
        'c': 'с',
        'p': 'р',
        'o': 'о',
        'x': 'х',
        'y': 'у',
        't': 'т',
        'b': 'в',
        'm': 'м',
        'h': 'н',
        'k': 'к',
        'й': 'и',
    }

    replaced_chars = ''.join(normalize_dict.get(ch, ch) for ch in name.lower())
    normalized = re.sub(r'[^а-я0-9]', '', replaced_chars, flags=re.UNICODE)
    return normalized


class BaseModel(models.Model):

    name = models.CharField(
        'название',
        max_length=150,
        help_text='макс 150 символов',
        unique=True,
    )
    is_published = models.BooleanField('опубликовано', default=True)

    normalized_name = models.CharField(
        max_length=200,
        unique=True,
        editable=False,
    )

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.normalized_name = normalize_name(self.name)
        super().save(*args, **kwargs)

    def clean(self):
        super().clean()
        normalized = normalize_name(self.name)
        self.normalized_name = normalize_name(normalized)
        if (
            self.__class__.objects.filter(normalized_name=normalized)
            .exclude(pk=self.pk)
            .exists()
        ):
            raise ValidationError('объект с похожим именем уже существует!')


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


__all__ = ['BaseModel']
