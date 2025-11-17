__all__ = ()


from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.views import View

from feedback.forms import AuthorForm, FeedbackForm, FileForm
from feedback.models import Files


class FeedbackView(View):
    template_name = 'feedback/feedback.html'

    def get(self, request):
        context = {
            'form': FeedbackForm(),
            'author': AuthorForm(),
            'files': FileForm(),
        }
        return render(request, self.template_name, context)

    def post(self, request):
        feedback_form = FeedbackForm(request.POST)
        author_form = AuthorForm(request.POST)
        file_form = FileForm(request.POST, request.FILES)

        if (
            feedback_form.is_valid()
            and author_form.is_valid()
            and file_form.is_valid()
        ):
            author_instance = author_form.save(commit=False)
            feedback_instance = feedback_form.save(commit=False)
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
                subject=f'feedback from {author_instance.name}',
                message=feedback_instance.text,
                from_email=settings.MAIL,
                recipient_list=[author_instance.mail],
                fail_silently=False,
            )
            messages.success(request, 'Ваше сообщение отправлено')
            return redirect('feedback:feedback')

        context = {
            'form': feedback_form,
            'author': author_form,
            'files': file_form,
        }
        return render(request, self.template_name, context)
