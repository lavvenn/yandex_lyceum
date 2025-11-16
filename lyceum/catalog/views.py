__all__ = ()

from datetime import timedelta

from django.db import models
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from catalog.models import Category, Item, Tag
from rating.forms import RatingForm
from rating.models import Rating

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
    template = 'catalog/item_list_categories.html'

    qs = Item.objects.published().select_related(
        Item.category.field.name,
        Item.main_image.field.name,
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

    items = (
        qs.prefetch_related(prefetch)
        .only(*only_fields)
        .order_by(
            f'{Item.category.field.name}__{Category.name.field.name}',
            Item.name.field.name,
        )
    )

    return render(request, template, {'items': items})


def item_detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    ratings_stats = item.ratings.aggregate(
        avg=models.Avg('value'),
        count=models.Count('id'),
    )

    user_rating = None
    rating_form = None

    if request.user.is_authenticated:
        user_rating = Rating.objects.filter(
            item=item,
            user=request.user,
        ).first()
        if request.method == 'POST':
            rating_form = RatingForm(request.POST, instance=user_rating)
            if rating_form.is_valid():
                rating = rating_form.save(commit=False)
                rating.user = request.user
                rating.item = item
                rating.save()
                return redirect('catalog:item', pk=pk)
        else:
            rating_form = RatingForm(instance=user_rating)

    context = {
        'item': item,
        'avg_rating': ratings_stats['avg'],
        'ratings_count': ratings_stats['count'],
        'user_rating': user_rating,
        'rating_form': rating_form,
    }
    return render(request, 'catalog/item.html', context)
