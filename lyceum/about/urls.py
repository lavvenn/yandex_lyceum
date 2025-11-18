import django.urls
from django.views.generic import TemplateView

app_name = 'about'

urlpatterns = [
    django.urls.path(
        '',
        TemplateView.as_view(template_name='about/about.html'),
        name='about',
    ),
]
