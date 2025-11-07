__all__ = ['feedback']
from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import AuthorForm, FeedbackForm, FileForm
from feedback.models import Files


def feedback(request):
    template = 'feedback/feedback.html'
    if request.method == 'POST':
        feedback_form = FeedbackForm(request.POST or None)
        author_form = AuthorForm(request.POST or None)
        file_form = FileForm(
            request.POST or None,
            request.FILES or None,
        )
        if (
            feedback_form.is_valid()
            and author_form.is_valid()
            and file_form.is_valid()
        ):
            feedback_instance = feedback_form.save(commit=False)
            author_instance = author_form.save(commit=False)
            author_instance.feedback = feedback_instance
            feedback_instance.save()
            author_instance.save()
            files = file_form.cleaned_data.get('files', [])
            for file in files:
                if file:
                    Files.objects.create(
                        feedback=feedback_instance,
                        file=file,
                    )

            send_mail(
                subject=f'feedback from{author_instance.name}',
                message=feedback_instance.text,
                from_email=settings.MAIL,
                recipient_list=[author_instance.mail],
                fail_silently=False,
            )
            messages.success(request, 'Ваше сообщение отправлено')
            return redirect('feedback:feedback')
    else:
        feedback_form = FeedbackForm()
        author_form = AuthorForm()
        file_form = FileForm()

    return render(
        request,
        template,
        {
            'content': feedback_form,
            'author': author_form,
            'files': file_form,
        },
    )
