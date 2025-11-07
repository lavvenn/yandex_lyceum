__all__ = ()

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings, TestCase
from django.urls import reverse

from feedback.models import Feedback, Files


@override_settings(MEDIA_ROOT='/tmp/test_media/')
class TestFeedbackForm(TestCase):

    def test_form_in_context(self):
        response = self.client.get(reverse('feedback:feedback'))

        self.assertIn('content', response.context)

    def test_form_labels(self):
        content_form = self.client.get(reverse('feedback:feedback')).context[
            'content'
        ]
        author_form = self.client.get(reverse('feedback:feedback')).context[
            'author'
        ]

        self.assertEqual(author_form.fields['name'].label, 'Имя')
        self.assertEqual(content_form.fields['text'].label, 'Текстовое поле')
        self.assertEqual(author_form.fields['mail'].label, 'Почта')

    def test_form_help_texts(self):
        content_form = self.client.get(reverse('feedback:feedback')).context[
            'content'
        ]
        author_form = self.client.get(reverse('feedback:feedback')).context[
            'author'
        ]

        self.assertEqual(
            author_form.fields['name'].help_text,
            'введите ваше имя',
        )
        self.assertEqual(
            content_form.fields['text'].help_text,
            'введите сообщение',
        )
        self.assertEqual(
            author_form.fields['mail'].help_text,
            'введите вашу почту',
        )

    def test_feedback_form_redirect(self):
        form_data = {
            'name': 'Ivan',
            'text': 'Test message',
            'mail': 'ivan@example.com',
        }
        response = self.client.post(
            reverse('feedback:feedback'),
            data=form_data,
            follow=True,
        )

        self.assertRedirects(
            response,
            reverse('feedback:feedback'),
            fetch_redirect_response=False,
        )
        self.assertIn(
            'Ваше сообщение отправлено',
            [message.message for message in response.context['messages']],
        )

    def test_feedback_form_shows_errors(self):
        response = self.client.post(
            reverse('feedback:feedback'),
            data={
                'name': 'test name',
            },
        )
        self.assertFormError(
            response.context['content'],
            'text',
            'Пожалуйста, введите сообщение',
        )
        self.assertFormError(
            response.context['author'],
            'mail',
            'Обязательное поле.',
        )

    def test_feedback_creation_on_valid_form(self):
        data = {
            'name': 'Иван',
            'mail': 'ivan@example.com',
            'text': 'Тестовое сообщение',
            'status': 'received',
        }

        self.client.post(reverse('feedback:feedback'), data)
        self.assertEqual(Feedback.objects.count(), 1)

    def test_files_creation_on_valid_form(self):
        file_data = SimpleUploadedFile('testfile.txt', b'file content')
        data = {
            'name': 'Иван',
            'mail': 'ivan@example.com',
            'text': 'Тестовое сообщение',
            'status': 'received',
            'files': file_data,
        }
        self.client.post(
            reverse('feedback:feedback'),
            data=data,
        )
        self.assertEqual(Files.objects.count(), 1)
