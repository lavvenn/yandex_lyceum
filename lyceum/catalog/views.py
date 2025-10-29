__all__ = ()

from datetime import timedelta
import os
import random
from urllib.parse import unquote

from django.conf import settings
from django.db import models
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from catalog.models import Images, Item, Tag


def download_media(request, path):
    decoded_path = unquote(path)
    file_path = os.path.join(settings.MEDIA_ROOT, decoded_path)
    if not os.path.exists(file_path):
        raise Http404('Файл не найден')
    filename = os.path.basename(file_path)
    response = FileResponse(
        open(file_path, 'rb'), as_attachment=True, filename=filename,
    )
    return response


def new_items(request):
    week_ago = timezone.now() - timedelta(days=7)
    items = list(Item.objects.filter(created_at__gte=week_ago))
    items = random.sample(items, min(len(items), 5))
    return render(
        request,
        'catalog/item_list.html',
        {'items': items, 'title': 'Новинки'},
    )


def friday_items(request):
    items = Item.objects.filter(
        updated_at__week_day=6,
    ).order_by(
        '-updated_at',
    )[:5]
    return render(
        request,
        'catalog/item_list.html',
        {'items': items, 'title': 'Пятница'},
    )


def unverified_items(request):
    items = Item.objects.filter(created_at=models.F('updated_at'))
    return render(
        request,
        'catalog/item_list.html',
        {'items': items, 'title': 'Непроверенное'},
    )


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
