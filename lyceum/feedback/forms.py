__all__ = ()

from django import forms

from feedback import models


class FeedbackForm(forms.ModelForm):

    class Meta:
        model = models.Feedback

        exclude = (models.Feedback.created_at.field.name,)

        widgets = {
            models.Feedback.name.field.name: forms.TextInput(
                attrs={'class': 'form-control'},
            ),
            models.Feedback.text.field.name: forms.Textarea(
                attrs={'class': 'form-control'},
            ),
            models.Feedback.mail.field.name: forms.EmailInput(
                attrs={'class': 'form-control'},
            ),
        }

        error_messages = {
            models.Feedback.name.field.name: {
                'required': 'Пожалуйста, введите имя',
            },
            models.Feedback.text.field.name: {
                'required': 'Пожалуйста, введите сообщение',
            },
            models.Feedback.mail.field.name: {
                'required': 'Пожалуйста, введите email',
                'invalid': 'Введите корректный email',
            },
        }
