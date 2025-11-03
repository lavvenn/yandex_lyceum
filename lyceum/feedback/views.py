__all__ = ()

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback import forms


def feedback(request):
    form = forms.FeedbackForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():

        text = form.cleaned_data['text']
        mail = form.cleaned_data['mail']

        send_mail(
            'Feedback',
            text,
            settings.MAIL,
            [mail],
        )

        messages.info(request, 'ваше сообщение отправлено')
        return redirect('feedback:feedback')

    template = 'feedback/feedback.html'

    context = {
        'form': form,
    }

    return render(request, template, context)
