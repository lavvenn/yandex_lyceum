__all__ = ()

from http import HTTPStatus

from django.http import HttpResponse, HttpResponseNotAllowed
from django.views import View
from django.views.generic import FormView, ListView


from catalog.models import Item
from homepage.forms import EchoForm


class HomeView(ListView):
    model = Item
    template_name = 'homepage/home.html'
    context_object_name = 'items'

    queryset = Item.objects.on_main().order_by('name')


class CoffeeView(View):
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            profile = request.user.profile
            profile.coffee_count += 1
            profile.save()

        return HttpResponse('Я чайник', status=HTTPStatus.IM_A_TEAPOT)


class EchoFormView(FormView):
    template_name = 'homepage/echo.html'
    form_class = EchoForm

    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return HttpResponseNotAllowed(['GET'])


class EchoSubmitView(View):
    def post(self, request, *args, **kwargs):
        form = EchoForm(request.POST)
        if form.is_valid():
            return HttpResponse(
                form.cleaned_data['text'],
                content_type='text/plain; charset=utf-8',
            )

        return HttpResponse(status=400)

    def get(self, request, *args, **kwargs):
        return HttpResponseNotAllowed(['POST'])
