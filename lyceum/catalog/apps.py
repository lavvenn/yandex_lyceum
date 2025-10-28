__all__ = ()

from django.apps import AppConfig
from django_cleanup.signals import cleanup_pre_delete
from sorl.thumbnail import delete


def sorl_delete(**kwargs):
    delete(kwargs['file'])


class CatalogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'catalog'

    verbose_name = 'Каталог'

    def ready(self):
        cleanup_pre_delete.connect(sorl_delete)
        import catalog.signals

        assert catalog.signals
