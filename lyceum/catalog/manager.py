__all__ = ()

from datetime import timedelta

from django.db import models
from django.utils import timezone

NUMBER_OF_FRIDAY_ITEMS = 5


class ItemManager(models.Manager):
    def published(self):
        from catalog.models import Category, Item, Tag

        base_qs = self.get_queryset()
        filtered_qs = base_qs.filter(is_published=True).filter(
            category__is_published=True,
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

    def new_five_items(self):
        from catalog.models import Item

        one_week_ago = timezone.now() - timedelta(days=7)

        published_items = Item.objects.published()

        filtred_items = published_items.filter(created_at__gte=one_week_ago)

        return filtred_items.order_by('?')[:5]

    def friday_updated_items(self):
        from catalog.models import Item

        published_items = Item.objects.published()

        filtred_items = published_items.filter(updated_at__week_day=6)

        return filtred_items.order_by('-updated_at')[:NUMBER_OF_FRIDAY_ITEMS]

    def unverified_items(self):
        from catalog.models import Item

        return (
            Item.objects.published()
            .annotate(
                created_sec=models.functions.TruncSecond('created_at'),
                updated_sec=models.functions.TruncSecond('updated_at'),
            )
            .filter(created_sec=models.F('updated_sec'))
        )
