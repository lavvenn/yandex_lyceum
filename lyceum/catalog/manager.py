__all__ = ()

from django.db import models


class ItemManager(models.Manager):
    def published(self):
        return self.get_queryset().filter(
            is_published=True,
            category__is_published=True,
        )

    def on_main(self):
        from catalog.models import Category, Item, Tag

        base_qs = self.get_queryset()
        filtered_qs = (
            base_qs.filter(is_published=True)
            .filter(
                category__is_published=True,
            )
            .filter(is_on_main=True)
        )
        select_qs = filtered_qs.select_related(
            Item.category.field.name,
            Item.main_image.field.name,
        )
        prefetch = models.Prefetch(
            Item.tags.field.name,
            queryset=Tag.objects.filter(is_published=True).only(
                Tag.name.field.name,
            ),
        )
        prefetch_qs = select_qs.prefetch_related(prefetch)
        only_fields = [
            Item.name.field.name,
            f'{Item.category.field.name}__{Category.name.field.name}',
            Item.text.field.name,
            Item.main_image.field.name,
            f'{Item.tags.field.name}__{Tag.name.field.name}',
        ]
        return prefetch_qs.only(*only_fields)

    def item_detail(self):
        from catalog.models import Category, Item, Tag

        base_qs = Item.objects.filter(is_published=True)
        selected_qs = base_qs.select_related(
            Item.category.field.name,
            Item.main_image.field.name,
        )
        prefetch_qs = selected_qs.prefetch_related(
            models.Prefetch(
                Item.tags.field.name,
                queryset=Tag.objects.filter(is_published=True).only(
                    Tag.name.field.name,
                ),
            ),
        )

        return prefetch_qs.only(
            Item.name.field.name,
            f'{Item.category.field.name}__{Category.name.field.name}',
            Item.text.field.name,
            Item.main_image.field.name,
            Item.tags.field.name,
        )

    def published_with_all_related(self):
        from catalog.models import Category, Item, Tag

        qs = (
            self.get_queryset()
            .filter(
                is_published=True,
                category__is_published=True,
            )
            .select_related(
                Item.category.field.name,
                Item.main_image.field.name,
            )
        )

        prefetch = models.Prefetch(
            Item.tags.field.name,
            queryset=Tag.objects.filter(is_published=True).only(
                Tag.name.field.name,
            ),
        )

        only_fields = [
            Item.name.field.name,
            f'{Item.category.field.name}__{Category.name.field.name}',
            Item.text.field.name,
            Item.main_image.field.name,
            f'{Item.tags.field.name}__{Tag.name.field.name}',
        ]

        return (
            qs.prefetch_related(prefetch)
            .only(*only_fields)
            .order_by(
                f'{Item.category.field.name}__{Category.name.field.name}',
                Item.name.field.name,
            )
        )
