__all__ = ()

from django.test import TestCase
from django.urls import reverse


class TestFeedbackForm(TestCase):

    def test_form_in_context(self):
        response = self.client.get(reverse('feedback:feedback'))

        self.assertIn('form', response.context)

    def test_form_labels(self):
        form = self.client.get(reverse('feedback:feedback')).context['form']
        self.assertEqual(form.fields['name'].label, 'Имя')
        self.assertEqual(form.fields['text'].label, 'Текстовое поле')
        self.assertEqual(form.fields['email'].label, 'Почта')

    def test_form_help_texts(self):
        form = self.client.get(reverse('feedback:feedback')).context['form']
        self.assertEqual(form.fields['name'].help_text, 'введите ваше имя')
        self.assertEqual(form.fields['text'].help_text, 'введите сообщение')
        self.assertEqual(form.fields['email'].help_text, 'введите вашу почту')

    def test_feedback_form_redirect(self):
        form_data = {
            'name': 'Ivan',
            'text': 'Test message',
            'email': 'ivan@example.com',
        }
        response = self.client.post(
            reverse('feedback:feedback'),
            data=form_data,
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse('feedback:feedback'))
