__all__ = ()

from django.db.models import Count
from django.db.models.query import QuerySet
from django.test import TestCase
from django.urls import reverse

from catalog import models


class TestViewsContext(TestCase):
    fixtures = ['fixtures/data.json']

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.categories = models.Category.objects.all()
        cls.tags = models.Tag.objects.all()

        cls.on_start_count = models.Item.objects.filter(
            is_published=True,
        ).aggregate(count=Count('pk'))['count']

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
            is_published=True,
            is_on_main=True,
            text='просто превосходно тестовый товар',
            category=cls.categories[1],
        )

        cls.on_main_item.save()
        cls.not_on_main_item = models.Item(
            name='Тестовый не на главной ',
            is_published=True,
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

    def test_element_count(self):
        response = self.client.get(reverse('catalog:item_list'))

        self.assertEqual(
            len(response.context['items']),
            self.on_start_count + 3,
        )

    def test_context_type(self):
        response = self.client.get(reverse('catalog:item_list'))

        self.assertIsInstance(response.context['items'], QuerySet)
