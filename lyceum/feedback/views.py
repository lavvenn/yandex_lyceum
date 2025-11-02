__all__ = ()

from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.contrib import messages

from feedback import forms


def feedback(request):
    form = forms.FeedbackForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        send_mail(
            'Feedback',
            request.POST['text'],
            settings.SENDER_EMAIL_ADRESS,
            [request.POST['email']],
        )

        messages.info(request,'ваше сообщение отправлено')
        return redirect('feedback:feedback_form')
        

    template = 'feedback/feedback.html'

    context = {
        'form': form,
    }

    return render(request, template, context)
