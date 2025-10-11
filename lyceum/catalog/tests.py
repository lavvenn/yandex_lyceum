from http import HTTPStatus

from django import test


class StaticURLTests(test.TestCase):
    def test_catalog_endpoint(self):
        response = test.Client().get('/catalog/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_catalog_items_endpoint(self):
        for item in range(10):
            response = test.Client().get(f'/catalog/{item}/')
            self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_positive_numbers(self):
        valid_numbers = ['1', '123', '012', '001', '9999']
        for num in valid_numbers:
            response = self.client.get(f'/catalog/re/{num}/')
            expected = str(int(num))
            self.assertEqual(response.status_code, HTTPStatus.OK)
            self.assertContains(response, expected)

    def test_invalid_numbers(self):
        invalid_numbers = ['0', '-5', 'abc', '', '12-']
        for num in invalid_numbers:
            response = self.client.get(f'/catalog/re/{num}/')
            self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)


class ConverterEndpointTest(test.TestCase):
    def test_valid_numbers(self):
        for number in ['1', '123', '4567', '001', '012']:
            response = self.client.get(f'/catalog/converter/{number}/')
            expected = str(int(number))
            self.assertEqual(response.status_code, HTTPStatus.OK)
            self.assertContains(response, expected)

    def test_invalid_numbers(self):
        for number in ['0', '-5', 'abc', '']:
            response = self.client.get(f'/catalog/converter/{number}/')
            self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)
