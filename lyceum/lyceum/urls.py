from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path

from catalog import views


urlpatterns = [] + i18n_patterns(
    path('', include('homepage.urls')),
    path('about/', include('about.urls')),
    path('admin/', admin.site.urls),
    path('catalog/', include('catalog.urls')),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    prefix_default_language=False,
)

urlpatterns.append(
    re_path(
        r'^download/(?P<path>.+)$',
        views.download_media,
        name='download_media',
    ),
)

if settings.DEBUG:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += debug_toolbar_urls()

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
