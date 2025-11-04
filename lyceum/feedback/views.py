__all__ = ()

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback import forms


def feedback(request):
    form = forms.FeedbackForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            text = form.cleaned_data['text']
            mail = form.cleaned_data['mail']

            send_mail(
                'Feedback',
                text,
                settings.MAIL,
                [mail],
            )

            form.save()

            messages.success(request, 'Ваше сообщение отправлено')
            return redirect('feedback:feedback')

    return render(request, 'feedback/feedback.html', {'form': form})
