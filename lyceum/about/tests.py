from http import HTTPStatus

from django import test
from django.urls import reverse


class StaticURLTests(test.TestCase):
    def test_about_endpoint(self):
        response = self.client.get(reverse('about:about'))
        self.assertEqual(response.status_code, HTTPStatus.OK)


__all__ = ['StaticURLTests']
