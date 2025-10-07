from django.http import HttpResponse
from django.test import override_settings, TestCase
from django.test.client import RequestFactory
from lyceum.middleware import ReverseRussianWordsMiddleware


def sample_view(request):
    return HttpResponse('Я чайник')


class ReverseRussianWordsMiddlewareTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        ReverseRussianWordsMiddleware.counter = 0
        self.middleware = ReverseRussianWordsMiddleware(sample_view)

    def test_reverse_on_each_10th_response(self):
        for i in range(1, 21):
            request = self.factory.get('/')
            response = self.middleware(request)
            content = response.content.decode()
            if i % 10 == 0:
                self.assertIn('кинйач', content)
            else:
                self.assertIn('чайник', content)

    @override_settings(ALLOW_REVERSE=False)
    def test_middleware_disabled(self):
        middleware = ReverseRussianWordsMiddleware(sample_view)
        for i in range(20):
            request = self.factory.get('/')
            response = middleware(request)
            content = response.content.decode()
            self.assertIn('чайник', content)
            self.assertNotIn('кинйач', content)
