import django.urls

import catalog.views

urlpatterns = [
    django.urls.path('', catalog.views.item_list),
    django.urls.path('<int:pk>/', catalog.views.item_detail),
    django.urls.re_path(r're/(?P<number>[1-9]\d*)/$', catalog.views.item_re),
]
