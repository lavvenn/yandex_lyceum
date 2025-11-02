__all__ = ()

from http import HTTPStatus

from django import test
from django.urls import reverse

from lyceum.middleware import ReverseEatch10RuWordsMiddleware


class StaticURLTests(test.TestCase):

    def setUp(self):
        ReverseEatch10RuWordsMiddleware.requests_counter = 0

    def test_homepage_endpoint(self):
        url = reverse('homepage:home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_coffee_endpoint_status_and_text(self):
        url = reverse('homepage:coffee')
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
        self.assertIn('Я чайник', response.content.decode())
