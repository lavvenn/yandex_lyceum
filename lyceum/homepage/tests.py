from django import test
from http import HTTPStatus


class StaticURLTests(test.TestCase):
    def test_homepage_endpoint(self):
        response = test.Client().get('/')
        self.assertEqual(response.status_code, 200)

    def test_coffee_endpoint_status_and_text(self):
        url = '/coffee/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
        self.assertIn('Я чайник', response.content.decode())
