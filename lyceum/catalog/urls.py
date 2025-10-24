from django.urls import path, register_converter

from catalog import converters
import catalog.views

register_converter(converters.PositiveIntConverter, 'posint')

app_name = 'catalog'

urlpatterns = [
    path('', catalog.views.item_list, name='item_list'),
    path('<int:pk>/', catalog.views.item_detail, name='item'),
]
