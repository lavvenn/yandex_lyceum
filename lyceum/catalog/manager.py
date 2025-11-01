__all__ = ()

from django.db import models


class ItemManager(models.Manager):
    def published(self):
        from catalog.models import Category, Item, Tag

        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(category__is_published=True)
            .select_related(Item.category.field.name)
            .select_related(Item.main_image.field.name)
            .prefetch_related(
                models.Prefetch(
                    Item.tags.field.name,
                    queryset=Tag.objects.filter(is_published=True).only(
                        Tag.name.field.name,
                    ),
                ),
            )
            .only(
                Item.name.field.name,
                f'{Item.category.field.name}__{Category.name.field.name}',
                Item.text.field.name,
                Item.main_image.field.name,
                f'{Item.tags.field.name}__{Tag.name.field.name}',
            )
        )

    def on_main(self):
        from catalog.models import Category, Item, Tag

        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(is_on_main=True)
            .filter(category__is_published=True)
            .select_related(Item.category.field.name)
            .select_related(Item.main_image.field.name)
            .prefetch_related(
                models.Prefetch(
                    Item.tags.field.name,
                    queryset=Tag.objects.filter(is_published=True).only(
                        Tag.name.field.name,
                    ),
                ),
            )
            .only(
                Item.name.field.name,
                f'{Item.category.field.name}__{Category.name.field.name}',
                Item.text.field.name,
                Item.main_image.field.name,
                f'{Item.tags.field.name}__{Tag.name.field.name}',
            )
        )
