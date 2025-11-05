__all__ = ()

from django import forms

from feedback import models


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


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

    class Meta:
        model = models.Feedback

        exclude = (
            models.Feedback.created_on.field.name,
            models.Feedback.status.field.name,
            models.Feedback.author.field.name,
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


class FileForm(forms.ModelForm):

    class Meta:
        model = models.Files

        exclude = (models.Files.feedback.field.name,)

        widgets = {
            models.Files.file.field.name: MultipleFileInput(
                attrs={'multiple': True},
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})
