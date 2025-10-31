__all__ = ()

from datetime import datetime, timedelta

from django.db.models.query import QuerySet
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone


from catalog import models


class TestViewsContext(TestCase):
    fixtures = ['fixtures/data.json']

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls.published_tag = models.Tag(
            name='тестовый опубликованый',
            is_published=True,
            slug='testovi opublikovany',
        )
        cls.published_tag.save()

        cls.unpublished_tag = models.Tag(
            name='тестовый не опубликованый',
            is_published=False,
            slug='testovi ne opublikovany',
        )
        cls.unpublished_tag.save()

        cls.published_category = models.Category(
            name='тестовя опубликованая',
            is_published=True,
            slug='testovi opublikovany',
        )
        cls.published_category.save()

        cls.unpublished_category = models.Category(
            name='тестовя не опубликованая',
            is_published=False,
            slug='testovi ne opublikovany',
        )
        cls.unpublished_category.save()

        cls.unpublished_item = models.Item(
            name='Тестовый не опубликованый ',
            is_published=False,
            text='просто превосходно тестовый товар',
            category=cls.published_category,
        )

        cls.unpublished_item.save()

        cls.published_item = models.Item(
            name='Тестовый опубликованый ',
            is_published=True,
            text='просто превосходно тестовый товар',
            category=cls.published_category,
        )
        cls.published_item.save()

        cls.on_main_item = models.Item(
            name='Тестовый на главной ',
            is_published=True,
            is_on_main=True,
            text='просто превосходно тестовый товар',
            category=cls.published_category,
        )

        cls.on_main_item.save()
        cls.not_on_main_item = models.Item(
            name='Тестовый не на главной ',
            is_published=True,
            is_on_main=False,
            text='просто превосходно тестовый товар',
            category=cls.published_category,
        )

        cls.not_on_main_item.save()

    @classmethod
    def tearDownClass(cls):
        cls.published_category.delete()
        cls.unpublished_category.delete()
        cls.published_tag.delete()
        cls.unpublished_tag.delete()
        cls.published_item.delete()
        cls.unpublished_item.delete()
        cls.on_main_item.delete()
        cls.not_on_main_item.delete()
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
        items = response.context['items']

        self.assertEqual(len(items), 8)

    def test_context_type(self):
        response = self.client.get(reverse('catalog:item_list'))

        self.assertIsInstance(response.context['items'], QuerySet)

    def test_published_items_prefetch_related(self):
        response = self.client.get(reverse('catalog:item_list'))
        items = response.context['items']

        for item in items:
            self.assertIn(
                'tags',
                getattr(item, '_prefetched_objects_cache', {}),
            )

            for tag in item.tags.all():
                self.assertTrue(tag.is_published)

    def test_friday_context(self):

        if datetime.weekday(datetime.now()) == 4:
            response = self.client.get(reverse('catalog:friday_items'))
            self.assertIn(self.on_main_item, response.context['items'])

        else:
            firiday_item = models.Item(
                name='Тестовый пятница ',
                is_published=True,
                text='просто превосходно тестовый пятница',
                category=self.published_category,
            )
            firiday_item.save()

            aware_date = timezone.make_aware(datetime(2002, 10, 4))

            models.Item.objects.filter(pk=firiday_item.pk).update(
                created_at=aware_date,
                updated_at=aware_date,
            )
            firiday_item.refresh_from_db()

            response = self.client.get(reverse('catalog:friday_items'))
            self.assertIn(firiday_item, response.context['items'])
            firiday_item.delete()

    def test_unverified_context(self):

        unverified_item = models.Item(
            name='тестовый нетронутый',
            text='просто превосходно тестовый нетронутый',
            category=self.published_category,
        )

        unverified_item.save()

        upadted_item = models.Item(
            name='тестовый пока не тронутый',
            text='просто превосходно тестовый нетронутый',
            category=self.published_category,
        )

        upadted_item.save()

        models.Item.objects.filter(pk=upadted_item.pk).update(
            updated_at=timezone.make_aware(datetime.now() + timedelta(days=1)),
        )
        upadted_item.refresh_from_db()

        response = self.client.get(reverse('catalog:unverified_items'))

        self.assertIn(unverified_item, response.context['items'])
        self.assertNotIn(upadted_item, response.context['items'])
