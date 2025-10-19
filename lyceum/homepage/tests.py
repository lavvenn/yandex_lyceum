from http import HTTPStatus

from django import test
from django.urls import reverse


class StaticURLTests(test.TestCase):
    def test_homepage_endpoint(self):
        url = reverse('homepage:home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_coffee_endpoint_status_and_text(self):
        url = reverse('homepage:coffee')
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
        self.assertIn('Я чайник', response.content.decode())


__all__ = ['StaticURLTests']
