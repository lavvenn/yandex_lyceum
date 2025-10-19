from http import HTTPStatus


from django.http import HttpResponse
from django.shortcuts import render


def home(request):

    template = 'homepage/home.html'

    context = {'items': list(range(1, 7))}

    return render(request, template, context)


def coffee(request):
    return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)


__all__ = ['home', 'coffee']
