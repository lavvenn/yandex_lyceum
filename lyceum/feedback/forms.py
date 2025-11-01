__all__ = ()

from django import forms

from feedback import models


class FeedbackForm(forms.ModelForm):

    class Meta:
        model = models.Feedback
        fields = (
            models.Feedback.name.field.name,
            models.Feedback.text.field.name,
            models.Feedback.email.field.name,
        )

        widgets = {
            models.Feedback.text.field.name: forms.Textarea(
                attrs={'class': 'form-control'},
            ),
        }
