from django.http import HttpResponse
from django.test import override_settings, TestCase
from django.test.client import RequestFactory

from lyceum.middleware import ReverseEatch10thRussianWordsMiddleware


def example_view(request):
    return HttpResponse('Я чайник')


class ReverseEatch10thRussianWordsMiddlewareTests(TestCase):
    def setUp(self):
        self.request_factory = RequestFactory()
        ReverseEatch10thRussianWordsMiddleware.counter = 0
        self.middleware_instance = ReverseEatch10thRussianWordsMiddleware(example_view)

    def test_reverses_words_every_10th_response(self):
        for response_number in range(1, 21):
            request = self.request_factory.get('/')
            response = self.middleware_instance(request)
            response_text = response.content.decode()
            if response_number % 10 == 0:
                self.assertIn('кинйач', response_text)
            else:
                self.assertIn('чайник', response_text)

    @override_settings(ALLOW_REVERSE=False)
    def test_no_reversal_when_disabled(self):
        disabled_middleware = ReverseEatch10thRussianWordsMiddleware(example_view)
        for _ in range(20):
            request = self.request_factory.get('/')
            response = disabled_middleware(request)
            response_text = response.content.decode()
            self.assertIn('чайник', response_text)
            self.assertNotIn('кинйач', response_text)
