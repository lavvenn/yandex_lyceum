__all__ = ()

from django import forms

from feedback import models


class FeedbackForm(forms.ModelForm):

    class Meta:
        model = models.Feedback

        exclude = (
            models.Feedback.created_on.field.name,
            models.Feedback.status.field.name,
        )

        widgets = {
            models.Feedback.name.field.name: forms.TextInput(),
            models.Feedback.text.field.name: forms.Textarea(),
            models.Feedback.mail.field.name: forms.EmailInput(),
        }

        error_messages = {
            models.Feedback.text.field.name: {
                'required': 'Пожалуйста, введите сообщение',
            },
            models.Feedback.mail.field.name: {
                'required': 'Пожалуйста, введите email',
                'invalid': 'Введите корректный email',
            },
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})
