__all__ = ()

from django.db import models


class Feedback(models.Model):
    name = models.CharField('имя', help_text='введите ваше имя', blank=True)
    text = models.CharField(
        'текстовое поле',
        help_text='введите сообщение',
    )

    created_on = models.DateTimeField(
        auto_now_add=True,
        verbose_name='создано',
    )

    mail = models.EmailField('почта', help_text='введите вашу почту')
