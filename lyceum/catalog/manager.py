__all__ = ()

from django.db import models


class ItemManager(models.Manager):
    def published(self):
        from catalog.models import Item, Tag

        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(category__is_published=True)
            .select_related(Item._meta.get_field('category').name)
            .select_related(Item._meta.get_field('main_image').name)
            .prefetch_related(
                models.Prefetch(
                    Item._meta.get_field('tags').name,
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only(
                Item._meta.get_field('id').name,
                Item._meta.get_field('name').name,
                Item._meta.get_field('category').name,
                Item._meta.get_field('text').name,
                Item._meta.get_field('main_image').name,
                Item._meta.get_field('tags').name,
            )
        )

    def on_main(self):
        from catalog.models import Item, Tag

        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(is_on_main=True)
            .filter(category__is_published=True)
            .select_related(Item._meta.get_field('category').name)
            .select_related(Item._meta.get_field('main_image').name)
            .prefetch_related(
                models.Prefetch(
                    Item._meta.get_field('tags').name,
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only(
                Item._meta.get_field('id').name,
                Item._meta.get_field('name').name,
                Item._meta.get_field('category').name,
                Item._meta.get_field('text').name,
                Item._meta.get_field('main_image').name,
                Item._meta.get_field('tags').name,
            )
        )
