from django import test


class StaticURLTests(test.TestCase):
    def test_catalog_endpoint(self):
        response = test.Client().get('/catalog/')
        self.assertEqual(response.status_code, 200)

    def test_catalog_items_endpoint(self):
        for item in range(10):
            response = test.Client().get(f'/catalog/{item}/')
            self.assertEqual(response.status_code, 200)

    def test_positive_numbers(self):
        valid_numbers = ['1', '123', '9999']
        for num in valid_numbers:
            response = self.client.get(f'/catalog/re/{num}/')
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, num)

    def test_invalid_numbers(self):
        invalid_numbers = ['0', '-5', '012', '001', 'abc', '', '12-']
        for num in invalid_numbers:
            response = self.client.get(f'/catalog/re/{num}/')
            self.assertEqual(response.status_code, 404)
