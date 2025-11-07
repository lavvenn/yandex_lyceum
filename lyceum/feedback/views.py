__all__ = ()

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import AuthorForm, FeedbackForm, FileForm
from feedback.models import Files


def feedback(request):
    template = 'feedback/feedback.html'

    if request.method == 'POST':

        content = FeedbackForm(request.POST or None)
        files = FileForm(request.POST or None, request.FILES or None)
        author = AuthorForm(request.POST or None)

        if content.is_valid() and author.is_valid() and files.is_valid():

            feedback = content.save(commit=False)
            author_instance = author.save(commit=False)
            author_instance.feedback = feedback
            author_instance.save()
            feedback.save()
            send_mail(
                'Feedback',
                feedback.text,
                settings.MAIL,
                [author_instance.mail],
            )

            uploded_files = files.cleaned_data.get('files', [])
            for f in uploded_files:
                Files.objects.create(feedback=feedback, file=f)

            messages.success(request, 'Ваше сообщение отправлено')
            return redirect('feedback:feedback')
    else:
        content = FeedbackForm()
        author = AuthorForm()
        files = FileForm()

    return render(
        request,
        template,
        {'content': content, 'files': files, 'author': author},
    )
