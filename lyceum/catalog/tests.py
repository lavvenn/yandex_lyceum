from django import test


class StaticURLTests(test.TestCase):
    def test_catalog_endpoint(self):
        response = test.Client().get('/catalog/')
        self.assertEqual(response.status_code, 200)

    def test_catalog_items_endpoint(self):
        for item in range(10):
            response = test.Client().get(f'/catalog/{item}/')
            self.assertEqual(response.status_code, 200)
