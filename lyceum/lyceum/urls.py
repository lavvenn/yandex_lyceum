from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from rest_framework import routers


from api.views import ItemViewSet

router = routers.DefaultRouter()

router.register(r'items', ItemViewSet)

urlpatterns = [] + i18n_patterns(
    path('', include('homepage.urls')),
    path('about/', include('about.urls')),
    path('admin/', admin.site.urls),
    path('users/', include('users.urls')),
    path('users/', include('django.contrib.auth.urls')),
    path('catalog/', include('catalog.urls')),
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('download/', include('download.urls')),
    path('feedback/', include('feedback.urls')),
    path('statistics/', include('statistics_app.urls')),
    path('api/', include(router.urls)),
    path('i18n/', include('django.conf.urls.i18n')),
    prefix_default_language=False,
)


if settings.DEBUG:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += debug_toolbar_urls()

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
