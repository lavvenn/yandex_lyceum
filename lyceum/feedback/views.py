__all__ = ()

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import FeedbackForm, FileForm
from feedback.models import Author, Files


def feedback(request):
    content = FeedbackForm(request.POST or None)
    files = FileForm(request.POST or None)

    if request.method == 'POST':
        if content.is_valid():
            text = content.cleaned_data['text']
            mail = content.cleaned_data['mail']

            personal_data = Author.objects.create(
                name=content.cleaned_data['name'],
                mail=content.cleaned_data['mail'],
            )
            feedback = content.save(commit=False)
            feedback.author = personal_data

            send_mail(
                'Feedback',
                text,
                settings.MAIL,
                [mail],
            )

            feedback = content.save()
            uploded_files = request.FILES.getlist('file')
            for f in uploded_files:
                Files.objects.create(feedback=feedback, file=f)

            messages.success(request, 'Ваше сообщение отправлено')
            return redirect('feedback:feedback')

    return render(
        request,
        'feedback/feedback.html',
        {'content': content, 'files': files},
    )
