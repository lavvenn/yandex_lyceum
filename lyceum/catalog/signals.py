__all__ = ()

from django.db.models.signals import post_save
from django.dispatch import receiver

from catalog.models import Category, Tag  # ваш путь к моделям
from core.utils import normalize_name


@receiver(post_save, sender=Tag)
@receiver(post_save, sender=Category)
def update_tag_normalized_name(sender, instance, created, **kwargs):
    if instance.name and instance.normalized_name != normalize_name(
        instance.name,
    ):
        sender.objects.filter(pk=instance.pk).update(
            normalized_name=normalize_name(instance.name),
        )
