from django.urls import path

import catalog.views

app_name = 'catalog'

urlpatterns = [
    path('', catalog.views.ItemListView.as_view(), name='item_list'),
    path('<int:pk>/', catalog.views.ItemDetailView.as_view(), name='item'),
    path('new/', catalog.views.NewItemsView.as_view(), name='new_items'),
    path(
        'friday/',
        catalog.views.FridayItemsView.as_view(),
        name='friday_items',
    ),
    path(
        'unverified/',
        catalog.views.UnverifiedItemsView.as_view(),
        name='unverified_items',
    ),
]
