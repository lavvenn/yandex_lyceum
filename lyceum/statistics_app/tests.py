__all__ = []
from http import HTTPStatus

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from catalog.models import Category, Item
from rating.models import Rating

User = get_user_model()


class ItemDetailViewTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(
            name='category',
            slug='test-category',
        )
        cls.test1 = User.objects.create_user(
            username='test1',
            password='1234qwer0',
        )
        cls.user2 = User.objects.create_user(
            username='user2',
            password='1234qwer0',
        )
        cls.item1 = Item.objects.create(name='first', category=cls.category)
        cls.item2 = Item.objects.create(name='second', category=cls.category)

        cls.rating1_high = Rating.objects.create(
            user=cls.test1,
            item=cls.item1,
            value=5,
        )
        cls.rating1_low = Rating.objects.create(
            user=cls.test1,
            item=cls.item2,
            value=1,
        )
        cls.rating2_high = Rating.objects.create(
            user=cls.user2,
            item=cls.item2,
            value=5,
        )
        cls.rating2_low = Rating.objects.create(
            user=cls.user2,
            item=cls.item1,
            value=1,
        )

    def test_correct_best_user1(self):
        url = reverse('statistics:best', kwargs={'name': 'test1'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.context['item'], self.item1)

    def test_correct_worst_user1(self):
        url = reverse('statistics:worst', kwargs={'name': 'test1'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.context['item'], self.item2)

    def test_corr_best_user2(self):
        url = reverse('statistics:best', kwargs={'name': 'user2'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.context['item'], self.item2)

    def test_corr_worst_user2(self):
        url = reverse('statistics:worst', kwargs={'name': 'user2'})
        response = self.client.get(url)

        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertEqual(response.context['item'], self.item1)

    def test_wrong_user(self):
        url = reverse('statistics:best', kwargs={'name': 'WHO I AM'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)
