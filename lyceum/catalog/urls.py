from django.urls import path

import catalog.views

app_name = 'catalog'

urlpatterns = [
    path('', catalog.views.item_list, name='item_list'),
    path('<int:pk>/', catalog.views.item_detail, name='item'),
    path('new/', catalog.views.new_items, name='new_items'),
    path('friday/', catalog.views.friday_items, name='friday_items'),
    path(
        'unverified/',
        catalog.views.unverified_items,
        name='unverified_items',
    ),
]
