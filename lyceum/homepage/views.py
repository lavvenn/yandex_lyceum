from http import HTTPStatus


from django.http import HttpResponse
from django.shortcuts import render


def home(request):

    template = 'homepage/home.html'

    context = {'items': [i for i in range(1, 6)]}

    return render(request, template, context)


def coffee(request):
    return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)
