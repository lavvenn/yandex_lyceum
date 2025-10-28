__all__ = ()

from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render
from django.utils.text import Truncator

from catalog.models import Item


def home(request):
    template = 'homepage/home.html'
    items = Item.objects.published().filter(is_on_main=True).order_by('name')

    truncated_items = []
    for item in items:
        truncated_text = Truncator(item.text).words(10, truncate='...')
        item.text = truncated_text
        truncated_items.append(item)

    context = {'items': truncated_items}
    return render(request, template, context)


def coffee(request):
    return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)
