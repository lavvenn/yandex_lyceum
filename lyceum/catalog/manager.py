__all__ = ()

from django.db import models


class ItemManager(models.Manager):
    def published(self):
        from catalog.models import Tag

        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(category__is_published=True)
            .select_related('category')
            .select_related('main_image')
            .prefetch_related(
                models.Prefetch(
                    'tags',
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only(
                'pk',
                'name',
                'category__name',
                'text',
                'main_image__image',
                'tags',
            )
        )

    def on_main(self):
        from catalog.models import Tag

        return (
            self.get_queryset()
            .filter(is_published=True)
            .filter(is_on_main=True)
            .filter(category__is_published=True)
            .select_related('category')
            .select_related('main_image')
            .prefetch_related(
                models.Prefetch(
                    'tags',
                    queryset=Tag.objects.filter(is_published=True).only(
                        'name',
                    ),
                ),
            )
            .only(
                'pk',
                'name',
                'category__name',
                'text',
                'main_image__image',
                'tags',
            )
        )
