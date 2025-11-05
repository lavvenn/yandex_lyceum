__all__ = ()

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import AuthorForm, FeedbackForm, FileForm
from feedback.models import Files


def feedback(request):
    content = FeedbackForm(request.POST or None)
    files = FileForm(request.POST or None)
    author = AuthorForm(request.POST or None)

    if request.method == 'POST':
        if content.is_valid() and author.is_valid() and files.is_valid():
            text = content.cleaned_data['text']
            mail = author.cleaned_data['mail']

            personal_data = author.save()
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
        {'content': content, 'files': files, 'author': author},
    )
