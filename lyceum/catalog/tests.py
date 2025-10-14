from http import HTTPStatus

from django import test
from django.core.validators import ValidationError
from parameterized import parameterized_class

from catalog import models


@parameterized_class(
    ('valid_numbers', 'invalid_numbers'),
    [
        (['1', '123', '012', '001', '9999'], ['0', '-5', 'abc', '', '12-']),
    ],
)
class StaticURLTests(test.TestCase):
    def test_catalog_endpoint(self):
        response = test.Client().get('/catalog/')
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_catalog_items_endpoint(self):
        for item in range(10):
            response = test.Client().get(f'/catalog/{item}/')
            self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_positive_numbers(self):
        for num in self.valid_numbers:
            response = self.client.get(f'/catalog/re/{num}/')
            expected = str(int(num))
            self.assertEqual(response.status_code, HTTPStatus.OK)
            self.assertContains(response, expected)

    def test_invalid_numbers(self):
        for num in self.invalid_numbers:
            response = self.client.get(f'/catalog/re/{num}/')
            self.assertEqual(response.status_code, HTTPStatus.NOT_FOUND)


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


class ModelsTest(test.TestCase):
    fixtures = ['fixtures/data.json']

    categories = models.Category.objects.all()
    tags = models.Tag.objects.all()

    def test_item_creation(self):
        items_count = models.Item.objects.count()

        new_item = models.Item(
            name='тестовый',
            text='просто превосходно',
            category=self.categories[1],
        )
        new_item.full_clean()
        new_item.save()
        new_item.tags.set([self.tags[0], self.tags[1]])

        self.assertEqual(models.Item.objects.count(), items_count + 1)
        new_item.delete()

    def test_tag_creation(self):
        tags_count = models.Tag.objects.count()

        new_tag = models.Tag(name='Ещё тег', slug='esche-tag')
        new_tag.full_clean()
        new_tag.save()

        self.assertEqual(models.Tag.objects.count(), tags_count + 1)
        new_tag.delete()

    def test_category_creation(self):
        categories_count = models.Category.objects.count()

        new_category = models.Category(
            name='Ещё категория',
            slug='esche-category',
            weight=250,
        )
        new_category.full_clean()
        new_category.save()

        self.assertEqual(models.Category.objects.count(), categories_count + 1)
        new_category.delete()

    def test_valitator_negative(self):
        items_count = models.Item.objects.count()

        with self.assertRaises(ValidationError):
            new_item = models.Item(
                name='тестовый',
                text='просто как-то',
                category=self.categories[1],
            )
            new_item.full_clean()
            new_item.save()

        self.assertEqual(models.Item.objects.count(), items_count)

    def test_validator_positive(self):
        items_count = models.Item.objects.count()

        new_item = models.Item(
            name='тестовый',
            text='просто превосходно',
            category=self.categories[1],
        )

        try:
            new_item.full_clean()
        except ValidationError:
            self.fail(ValidationError)

        new_item.save()

        self.assertEqual(models.Item.objects.count(), items_count + 1)

        new_item.delete()

        new_item = models.Item(
            name='тестовый',
            text='просто. Превосходно!!!',
            category=self.categories[1],
        )

        try:
            new_item.full_clean()
        except ValidationError:
            self.fail(ValidationError)

        new_item.save()

        self.assertEqual(models.Item.objects.count(), items_count + 1)

        new_item.delete()

    def test_similar_names(self):
        items_count = models.Item.objects.count()

        item1 = models.Item(
            name='тестовый',
            text='просто. Превосходно!!!',
            category=self.categories[1],
        )
        item1.full_clean()
        item1.save()
        self.assertEqual(models.Item.objects.count(), items_count + 1)

        item2 = models.Item(
            name='tеsтoвый',  # похожие буквы из разных алфавитов
            text='просто. Превосходно!!!',
            category=self.categories[1],
        )
        with self.assertRaises(ValidationError):
            item2.full_clean()
