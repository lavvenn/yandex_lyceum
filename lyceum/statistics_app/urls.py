import django.urls

import statistics_app.views


app_name = 'statistics'

urlpatterns = [
    django.urls.path(
        'best/<str:name>/',
        statistics_app.views.ItemDetailView.as_view(),
        {'maximum': True},
        name='best',
    ),
    django.urls.path(
        'worst/<str:name>/',
        statistics_app.views.ItemDetailView.as_view(),
        {'maximum': False},
        name='worst',
    ),
    django.urls.path(
        'appreciated/',
        statistics_app.views.ItemListView.as_view(),
        name='appreciated',
    ),
    django.urls.path(
        'users/',
        statistics_app.views.UserStatsListView.as_view(),
        name='users-list',
    ),
]
