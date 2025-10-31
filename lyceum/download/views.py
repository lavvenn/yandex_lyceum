__all__ = ()

from urllib.parse import unquote

from django.conf import settings
from django.http import FileResponse, Http404


def download_media(request, path):
    decoded_path = unquote(path)
    file_path = settings.MEDIA_ROOT / decoded_path
    if not file_path.exists():
        raise Http404('Файл не найден')
    filename = file_path.name

    return FileResponse(
        open(file_path, 'rb'),
        as_attachment=True,
        filename=filename,
    )


def download_static(request, path):
    decoded_path = unquote(path)
    file_path = settings.STATICFILES_DIRS[0] / decoded_path
    print(file_path)
    if not file_path.exists():
        raise Http404('Файл не найден')
    filename = file_path.name

    return FileResponse(
        open(file_path, 'rb'),
        as_attachment=True,
        filename=filename,
    )
