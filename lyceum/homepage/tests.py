from django import test


class StaticURLTests(test.TestCase):
    def test_homepage_endpoint(self):
        response = test.Client().get('/')
        self.assertEqual(response.status_code, 200)

    def test_coffee_endpoint(self):
        response = test.Client().get('/coffee/')
        self.assertContains(response, 'Я чайник', status_code=418)
