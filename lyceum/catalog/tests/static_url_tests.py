__all__ = ()

from http import HTTPStatus

from django import test
from django.urls import reverse
from parameterized import parameterized_class


@parameterized_class(
    ('valid_numbers', 'invalid_numbers'),
    [
        (['1', '123', '012', '001', '9999'], ['0', '-5', 'abc', '', '12-']),
    ],
)
class StaticURLTests(test.TestCase):
    def test_catalog_endpoint(self):
        url = reverse('catalog:item_list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_catalog_items_endpoint(self):
        for item in range(10):
            url = reverse('catalog:item', args=[item])
            response = self.client.get(url)
            self.assertEqual(response.status_code, HTTPStatus.OK)
