__all__ = ()

from django.db import models
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from catalog.models import Images, Item, Tag


def item_list(request):
    template = 'catalog/item_list.html'

    items = (
        Item.objects.published()
        .select_related('category')
        .order_by('category__name', 'name')
    )

    context = {'items': items}
    return render(request, template, context)


def item_detail(request, pk):

    template = 'catalog/item.html'

    item = get_object_or_404(
        (
            Item.objects.filter(is_published=True)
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
                'name',
                'category__name',
                'text',
                'main_image__image',
                'tags',
            )
        ),
        pk=pk,
    )

    images = Images.objects.filter(item_id=pk)

    context = {'item': item, 'images': images}

    return render(request, template, context)


def item_re(request, number):
    return HttpResponse(f'<body>{int(number)}</body>')
