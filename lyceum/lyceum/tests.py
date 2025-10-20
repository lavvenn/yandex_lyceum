from http import HTTPStatus

from django.test import override_settings, TestCase

from lyceum.middleware import ReverseEatch10RuWordsMiddleware


class ReverseEatch10RuWordsMiddlewareTest(TestCase):
    def setUp(self):
        ReverseEatch10RuWordsMiddleware.requests_counter = 0

    def test_coffee_endpoint_with_middleware_by_default(self):
        for i in range(1, 11):
            response = self.client.get('/ru/coffee/')
            self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
            content = response.content.decode('utf-8')

            if i % 10 == 0:
                self.assertIn('кинйач', content)
            else:
                self.assertIn('чайник', content)

    @override_settings(ALLOW_REVERSE=True)
    def test_coffee_endpoint_with_middleware(self):
        for i in range(1, 11):
            response = self.client.get('/ru/coffee/')
            self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
            content = response.content.decode('utf-8')

            if i % 10 == 0:
                self.assertIn('кинйач', content)
            else:
                self.assertIn('чайник', content)

    @override_settings(ALLOW_REVERSE=False)
    def test_coffee_endpoint_without_middleware(self):
        for _ in range(20):
            response = self.client.get('/ru/coffee/')
            self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
            content = response.content.decode()
            self.assertIn('чайник', content)
            self.assertNotIn('кинйач', content)


__all__ = ['ReverseEatch10RuWordsMiddlewareTest']
