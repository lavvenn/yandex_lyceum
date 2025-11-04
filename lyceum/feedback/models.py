__all__ = ()

from django.conf import settings
from django.db import models


class Feedback(models.Model):

    STATUS_CHOICES = [
        ('received', 'получено'),
        ('processing', 'в обработке'),
        ('answered', 'ответ дан'),
    ]

    name = models.CharField('имя', help_text='введите ваше имя', blank=True)
    text = models.CharField(
        'текстовое поле',
        help_text='введите сообщение',
    )

    status = models.CharField(
        'статус',
        choices=STATUS_CHOICES,
        default='received',
    )

    created_on = models.DateTimeField(
        auto_now_add=True,
        verbose_name='создано',
    )

    mail = models.EmailField('почта', help_text='введите вашу почту')

    class Meta:
        verbose_name = 'обратная связь'
        verbose_name_plural = 'обратная связь'


class StatusLog(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    timestamp = models.DateTimeField(auto_now_add=True)
    feedback = models.ForeignKey(Feedback, on_delete=models.CASCADE)
    from_status = models.CharField(
        choices=Feedback.STATUS_CHOICES,
        db_column='from',
    )
    to_status = models.CharField(
        choices=Feedback.STATUS_CHOICES,
        db_column='to',
    )
