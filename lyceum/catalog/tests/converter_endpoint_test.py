from http import HTTPStatus

from django import test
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
            response = self.client.get(f'/catalog/converter/{number}/')
            expected = str(int(number))
            self.assertEqual(response.status_code, HTTPStatus.OK)
            self.assertContains(response, expected)

    def test_invalid_numbers(self):
        for number in self.invalid_numbers:
            response = self.client.get(f'/catalog/converter/{number}/')
            self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)
