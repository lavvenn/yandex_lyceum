__all__ = ()

from django.db import models


class Feedback(models.Model):
    name = models.CharField('имя')
    text = models.CharField('текстовое поле')

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='создано',
    )

    email = models.EmailField('почта')
