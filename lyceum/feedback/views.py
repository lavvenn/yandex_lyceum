__all__ = ()

from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback import forms


def feedback(request):
    form = forms.FeedbackForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        send_mail(
            'user',
            request.POST['text'],
            'test_email@django.com',
            [request.POST['email']],
        )

        return redirect('feedback:feedback_form')

    template = 'feedback/feedback.html'

    context = {
        'form': form,
    }

    return render(request, template, context)
