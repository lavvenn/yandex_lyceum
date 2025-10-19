from django.urls import path, re_path, register_converter

from catalog import converters
import catalog.views

register_converter(converters.PositiveIntConverter, 'posint')

app_name = 'catalog'

urlpatterns = [
    path('', catalog.views.item_list, name='item_list'),
    path('<int:pk>/', catalog.views.item_detail, name='item_detail'),
    re_path(
        r're/(?P<number>0*[1-9][0-9]*)/$',
        catalog.views.item_re,
        name='re',
    ),
    path(
        'converter/<posint:number>/',
        catalog.views.item_re,
        name='converter',
    ),
]
