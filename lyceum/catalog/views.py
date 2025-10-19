from django.http import HttpResponse
from django.shortcuts import render


def item_list(request):

    template = 'catalog/catalog.html'

    context = {'items': list(range(1, 10))}

    return render(request, template, context)


def item_detail(request, pk):

    template = 'catalog/item.html'

    context = {'pk': pk}

    return render(request, template, context)


def item_re(request, number):
    return HttpResponse(f'<body>{int(number)}</body>')


__all__ = ['item_list', 'item_detail', 'item_re']
