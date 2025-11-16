__all__ = ()

from django import forms

from rating.models import Rating


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = [Rating.value.field.name]
        widgets = {
            'value': forms.Select,
        }
        labels = {
            'value': 'Оценка',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.visible_fields():
            field.field.widget.attrs.update({'class': 'form-select'})
