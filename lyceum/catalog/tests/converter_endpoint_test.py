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
class ConverterEndpointTest(test.TestCase):
    def test_valid_numbers(self):
        for number in self.valid_numbers:
            url = reverse('catalog:converter', args=[number])
            expected = str(int(number))
            response = self.client.get(url)
            self.assertEqual(response.status_code, HTTPStatus.OK)
            self.assertContains(response, expected)

    def test_invalid_numbers(self):
        for number in self.invalid_numbers:
            url = reverse('catalog:converter', args=[number])
            response = self.client.get(url)
            self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)


__all__ = ['ConverterEndpointTest']
