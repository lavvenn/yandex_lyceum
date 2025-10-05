from django import test


class StaticURLTests(test.TestCase):
    def test_homepage_endpoint(self):
        response = test.Client().get('/')
        self.assertEqual(response.status_code, 200)
