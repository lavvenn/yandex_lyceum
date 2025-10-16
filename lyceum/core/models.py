import re

from django.db import models
from django.forms import ValidationError
from unidecode import unidecode


def normalize_name(name):
    return re.sub(r'[^a-z0-9]', '', unidecode(name.lower()))


class BaseModel(models.Model):

    name = models.TextField(
        'название',
        max_length=150,
        help_text='макс 150 символов',
        unique=True,
    )
    is_published = models.BooleanField('опубликовано', default=True)

    normalized_name = models.TextField(
        max_length=255,
        unique=True,
        editable=False,
    )

    def save(self, *args, **kwargs):
        self.normalized_name = normalize_name(self.name)
        super().save(*args, **kwargs)

    def clean(self):
        normalized = normalize_name(self.name)
        if (
            self.__class__.objects.filter(normalized_name=normalized)
            .exclude(pk=self.pk)
            .exists()
        ):
            raise ValidationError('объект с похожим именем уже существует.')

    class Meta:
        abstract = True
