from http import HTTPStatus

from django import test


class StaticURLTests(test.TestCase):
    def test_homepage_endpoint(self):
        response = test.Client().get('/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_coffee_endpoint_status_and_text(self):
        url = '/coffee/'
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
        self.assertIn('Я чайник', response.content.decode())
