__all__ = ()

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic.edit import FormView

from feedback.forms import FeedbackForm
from feedback.models import Files, PersonalData


class FeedbackFormView(FormView):
    form_class = FeedbackForm
    template_name = 'feedback/feedback.html'
    success_url = reverse_lazy('feedback:feedback')

    def form_valid(self, form):
        text = form.cleaned_data['text']
        mail = form.cleaned_data['mail']

        personal_data = PersonalData.objects.create(
            name=form.cleaned_data['name'],
            mail=form.cleaned_data['mail'],
        )
        feedback = form.save(commit=False)
        feedback.personal_data = personal_data

        send_mail(
            'Feedback',
            text,
            settings.MAIL,
            [mail],
        )

        feedback = form.save()
        files = self.request.FILES.getlist('file_field')
        for f in files:
            Files.objects.create(feedback=feedback, file=f)

        messages.success(self.request, 'Ваше сообщение отправлено')
        return super().form_valid(form)
