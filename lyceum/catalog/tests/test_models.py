from django import test
from django.core.validators import ValidationError

from catalog import models


class ModelsTest(test.TestCase):
    fixtures = ['fixtures/data.json']

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.categories = models.Category.objects.all()
        cls.tags = models.Tag.objects.all()

    @classmethod
    def tearDownClass(cls):
        cls.categories.delete()
        cls.tags.delete()
        super().tearDownClass()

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

        item1 = models.Item(
            name='А, я Hами Рей Нe Волк',
            text='просто превосходно',
            category=self.categories[1],
        )
        item1.full_clean()
        item1.save()

        item2 = models.Item(
            name='AяhamИ peИ нE boЛk!',
            text='просто превосходно',
            category=self.categories[1],
        )

        with self.assertRaises(ValidationError) as cm:
            item2.full_clean()
        self.assertIn(
            'объект с похожим именем уже существует!',
            str(cm.exception),
        )


__all__ = ['ModelsTest']
