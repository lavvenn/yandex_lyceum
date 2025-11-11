__all__ = ()

from django.conf import settings
from django.db import models


class Feedback(models.Model):

    STATUS_CHOICES = [
        ('received', 'получено'),
        ('processing', 'в обработке'),
        ('answered', 'ответ дан'),
    ]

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

    class Meta:
        verbose_name = 'обратная связь'
        verbose_name_plural = 'обратная связь'

    def __str__(self):
        return f'Обратная связь: {self.author.name[:15]}'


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
    to = models.CharField(
        choices=Feedback.STATUS_CHOICES,
    )


class Author(models.Model):
    name = models.CharField(
        'имя',
        max_length=255,
        blank=True,
        help_text='введите ваше имя',
    )
    mail = models.EmailField(
        'почта',
        blank=False,
        help_text='введите вашу почту',
        error_messages={
            'required': 'Пожалуйста, введите email',
            'invalid': 'Введите корректный email',
        },
    )

    feedback = models.OneToOneField(
        Feedback,
        on_delete=models.SET_NULL,
        related_name='author',
        verbose_name='обратная связь',
        null=True,
    )

    class Meta:
        verbose_name = 'автор'
        verbose_name_plural = 'автор'

    def __str__(self):
        return self.name


class Files(models.Model):

    def get_upload_path(self, filename):
        return f'uploads/{self.feedback_id}/{filename}'

    get_upload_path.short_description = 'путь к файлам'

    feedback = models.ForeignKey(
        Feedback,
        related_name='images',
        on_delete=models.CASCADE,
    )
    file = models.FileField(
        upload_to=get_upload_path,
        verbose_name='файлы',
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = 'файл'
        verbose_name_plural = 'файлы'
