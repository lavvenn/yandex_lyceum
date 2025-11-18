__all__ = ()

from django.urls import re_path

from download import views

app_name = 'download'

urlpatterns = [
    re_path(
        r'^static/(?P<path>.+)$',
        views.DownloadStaticView.as_view(),
        name='download_static',
    ),
    re_path(
        r'^(?P<path>.+)$',
        views.DownloadMediaView.as_view(),
        name='download_media',
    ),
]
