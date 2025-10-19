from http import HTTPStatus

from django import test
from django.urls import reverse


class StaticURLTests(test.TestCase):
    def test_about_endpoint(self):
        url = reverse('about:about')
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)


__all__ = ['StaticURLTests']
