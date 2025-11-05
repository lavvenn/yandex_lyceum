__all__ = ()

from django import forms

from feedback import models


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault('widget', MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            return [single_file_clean(d, initial) for d in data]

        return [single_file_clean(data, initial)]


class FeedbackForm(forms.ModelForm):

    name = forms.CharField(
        required=False,
        label='Имя',
        help_text='введите ваше имя',
    )
    mail = forms.EmailField(
        required=True,
        label='Почта',
        help_text='введите вашу почту',
        error_messages={
            'required': 'Пожалуйста, введите email',
            'invalid': 'Введите корректный email',
        },
    )
    file_field = MultipleFileField(required=False)

    class Meta:
        model = models.Feedback

        exclude = (
            models.Feedback.created_on.field.name,
            models.Feedback.status.field.name,
            models.Feedback.personal_data.field.name,
        )

        widgets = {
            'name': forms.TextInput(),
            models.Feedback.text.field.name: forms.Textarea(),
            'mail': forms.EmailInput(),
        }

        error_messages = {
            models.Feedback.text.field.name: {
                'required': 'Пожалуйста, введите сообщение',
            },
            'mail': {
                'required': 'Пожалуйста, введите email',
                'invalid': 'Введите корректный email',
            },
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})
