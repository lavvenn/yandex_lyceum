import django.urls

import homepage.views

app_name = 'homepage'

urlpatterns = [
    django.urls.path('', homepage.views.HomeView.as_view(), name='home'),
    django.urls.path(
        'coffee/',
        homepage.views.CoffeeView.as_view(),
        name='coffee',
    ),
    django.urls.path(
        'echo/',
        homepage.views.EchoFormView.as_view(),
        name='echo',
    ),
    django.urls.path(
        'echo/submit/',
        homepage.views.EchoSubmitView.as_view(),
        name='echo_submit',
    ),
]
