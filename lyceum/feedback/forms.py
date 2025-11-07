__all__ = ()

from django import forms

from feedback import models


class MultipleFileInput(forms.FileInput):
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

    class Meta:
        model = models.Feedback

        exclude = (
            models.Feedback.created_on.field.name,
            models.Feedback.status.field.name,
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
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})


class FileForm(forms.Form):
    files = MultipleFileField(
        required=False,
        widget=MultipleFileInput(attrs={'class': 'form-control'}),
        label='Прикрепить файлы',
        help_text='Можно выбрать несколько файлов',
    )

    class Meta:
        exclude = ['feedback']


class AuthorForm(forms.ModelForm):
    class Meta:
        model = models.Author
        fields = '__all__'

        exclude = (models.Author.feedback.field.name,)

        widgets = {
            'name': forms.TextInput(),
            'mail': forms.EmailInput(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-control'})
