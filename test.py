__all__ = ['feedback']
from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render

from feedback.forms import FeedbackAuthorForm, FeedbackFileForm, FeedbackForm
from feedback.models import FeedbackFile


def feedback(request):
    template = 'feedback/feedback.html'
    if request.method == 'POST':
        feedback_form = FeedbackForm(request.POST or None)
        author_form = FeedbackAuthorForm(request.POST or None)
        file_form = FeedbackFileForm(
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
                    FeedbackFile.objects.create(
                        feedback=feedback_instance,
                        file=file,
                    )

            send_mail(
                subject=f'Обратная связь от {author_instance.name}',
                message=feedback_instance.text,
                from_email=settings.DJANGO_MAIL,
                recipient_list=[author_instance.mail],
                fail_silently=False,
            )
            messages.success(request, 'Форма успешно отправлена!')
            return redirect('feedback:feedback')
    else:
        feedback_form = FeedbackForm()
        author_form = FeedbackAuthorForm()
        file_form = FeedbackFileForm()

    return render(
        request,
        template,
        {
            'form_feedback': feedback_form,
            'form_author': author_form,
            'form_files': file_form,
        },
    )