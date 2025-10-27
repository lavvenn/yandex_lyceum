__all__ = ()

from http import HTTPStatus

from django.test import override_settings, TestCase
from django.urls import reverse

from catalog import models
from lyceum.middleware import ReverseEatch10RuWordsMiddleware


class ReverseEatch10RuWordsMiddlewareTest(TestCase):
    def setUp(self):
        ReverseEatch10RuWordsMiddleware.requests_counter = 0

    def test_coffee_endpoint_with_middleware_by_default(self):
        for i in range(1, 11):
            response = self.client.get('/coffee/')
            self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
            content = response.content.decode('utf-8')

            if i % 10 == 0:
                self.assertIn('кинйач', content)
            else:
                self.assertIn('чайник', content)

    @override_settings(ALLOW_REVERSE=True)
    def test_coffee_endpoint_with_middleware(self):
        for i in range(1, 11):
            response = self.client.get('/coffee/')
            self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
            content = response.content.decode('utf-8')

            if i % 10 == 0:
                self.assertIn('кинйач', content)
            else:
                self.assertIn('чайник', content)

    @override_settings(ALLOW_REVERSE=False)
    def test_coffee_endpoint_without_middleware(self):
        for _ in range(20):
            response = self.client.get('/coffee/')
            self.assertEqual(response.status_code, HTTPStatus.IM_A_TEAPOT)
            content = response.content.decode()
            self.assertIn('чайник', content)
            self.assertNotIn('кинйач', content)


class TestViewsContext(TestCase):
    fixtures = ['fixtures/data.json']

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.categories = models.Category.objects.all()
        cls.tags = models.Tag.objects.all()

        cls.unpublished_item = models.Item(
            name='Тестовый не опубликованый ',
            is_published=False,
            text='просто превосходно тестовый товар',
            category=cls.categories[1],
        )

        cls.unpublished_item.save()
        cls.published_item = models.Item(
            name='Тестовый опубликованый ',
            is_published=True,
            text='просто превосходно тестовый товар',
            category=cls.categories[1],
        )
        cls.published_item.save()

        cls.on_main_item = models.Item(
            name='Тестовый на главной ',
            is_on_main=True,
            text='просто превосходно тестовый товар',
            category=cls.categories[1],
        )

        cls.on_main_item.save()
        cls.not_on_main_item = models.Item(
            name='Тестовый не на главной ',
            is_on_main=False,
            text='просто превосходно тестовый товар',
            category=cls.categories[1],
        )

        cls.not_on_main_item.save()

    @classmethod
    def tearDownClass(cls):
        cls.categories.delete()
        cls.tags.delete()
        super().tearDownClass()

    def test_published_view(self):
        response = self.client.get(reverse('catalog:item_list'))

        self.assertNotIn(self.unpublished_item, response.context['items'])
        self.assertIn(self.published_item, response.context['items'])

    def test_on_main_view(self):
        response = self.client.get(reverse('homepage:home'))

        self.assertNotIn(self.not_on_main_item, response.context['items'])
        self.assertIn(self.on_main_item, response.context['items'])
