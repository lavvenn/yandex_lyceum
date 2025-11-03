__all__ = ()

from datetime import timedelta

from django.db import models
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from catalog.models import Category, Images, Item, Tag

NUMBER_OF_FRIDAY_ITEMS = 5


def new_items(request):
    one_week_ago = timezone.now() - timedelta(days=7)
    items = Item.objects.filter(created_at__gte=one_week_ago).order_by('?')[:5]
    context = {'items': items, 'title': 'Новинки'}
    return render(request, 'catalog/item_list.html', context)


def friday_items(request):
    items = Item.objects.filter(updated_at__week_day=6).order_by(
        '-updated_at',
    )[:NUMBER_OF_FRIDAY_ITEMS]
    context = {'items': items, 'title': 'Пятница'}
    return render(request, 'catalog/item_list.html', context)


def unverified_items(request):
    items = Item.objects.annotate(
        created_sec=models.functions.TruncSecond('created_at'),
        updated_sec=models.functions.TruncSecond('updated_at'),
    ).filter(created_sec=models.F('updated_sec'))
    context = {'items': items, 'title': 'Непроверенное'}
    return render(request, 'catalog/item_list.html', context)


def item_list(request):
    template = 'catalog/item_list categoryes.html'

    items = (
        Item.objects.published()
        .select_related(Item.category.field.name)
        .order_by(
            f'{Item.category.field.name}__{Category.name.field.name}',
            Item.name.field.name,
        )
    )

    context = {'items': items}
    return render(request, template, context)


def item_detail(request, pk):
    template = 'catalog/item.html'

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
    final_qs = prefetch_qs.only(
        Item.name.field.name,
        f'{Item.category.field.name}__{Category.name.field.name}',
        Item.text.field.name,
        Item.main_image.field.name,
        Item.tags.field.name,
    )

    item = get_object_or_404(final_qs, pk=pk)

    images = Images.objects.filter(item_id=pk)

    context = {'item': item, 'images': images}

    return render(request, template, context)


def item_re(request, number):
    return HttpResponse(f'<body>{int(number)}</body>')
