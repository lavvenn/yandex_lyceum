from http import HTTPStatus

from django import test


class StaticURLTests(test.TestCase):
    def test_about_endpoint(self):
        response = test.Client().get('/about/')
        self.assertEqual(response.status_code, HTTPStatus.OK)
