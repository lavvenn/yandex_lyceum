__all__ = ()

from django.shortcuts import get_object_or_404, render

from catalog.models import Category, Images, Item


def new_items(request):

    context = {'items': Item.objects.new_five_items(), 'title': 'Новинки'}

    return render(request, 'catalog/item_list.html', context)


def friday_items(request):

    context = {
        'items': Item.objects.friday_updated_items(),
        'title': 'Пятница',
    }

    return render(request, 'catalog/item_list.html', context)


def unverified_items(request):

    context = {
        'items': Item.objects.unverified_items(),
        'title': 'Непроверенное',
    }

    return render(request, 'catalog/item_list.html', context)


def item_list(request):
    template = 'catalog/item_list_categories.html'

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

    item = get_object_or_404(Item.objects.item_detail(), pk=pk)

    images = Images.objects.filter(item_id=pk)

    context = {'item': item, 'images': images}

    return render(request, template, context)
