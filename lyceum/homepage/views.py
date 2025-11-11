__all__ = ()

from http import HTTPStatus

from django.http import HttpResponse, HttpResponseNotAllowed
from django.shortcuts import render

from catalog.models import Item
from homepage.forms import EchoForm


def home(request):

    template = 'homepage/home.html'

    items = Item.objects.on_main().order_by('name')
    context = {'items': items}

    return render(request, template, context)


def coffee(request):
    if request.user.is_authenticated:
        profile = request.user.profile
        profile.coffee_count += 1
        profile.save()

    return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)


def echo_form(request):
    if request.method == 'GET':
        form = EchoForm(request.POST or None)

        context = {
            'form': form,
        }

        template = 'homepage/echo.html'

        return render(request, template, context)

    return HttpResponseNotAllowed(['GET'])


def echo_submit(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])

    form = EchoForm(request.POST)

    if form.is_valid():
        return HttpResponse(
            form.cleaned_data['text'],
            content_type='text/plain; charset=utf-8',
        )

    return None
