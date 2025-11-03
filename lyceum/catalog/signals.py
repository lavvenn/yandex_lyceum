__all__ = ()

from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.utils.timezone import now


from catalog.models import Category, Item, Tag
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


@receiver(pre_save, sender=Item)
def set_created_updated_dates(sender, instance, **kwargs):
    if not instance.created_at:
        instance.created_at = now()

    instance.updated_at = now()
