__all__ = ()

from http import HTTPStatus

from django.http import HttpResponse
from django.shortcuts import render

from catalog.models import Item


def home(request):

    template = 'homepage/home.html'

    items = Item.objects.published().filter(is_on_main=True).order_by('name')
    context = {'items': items}

    return render(request, template, context)


def coffee(request):
    return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)
