__all__ = ()

from django.contrib import admin
from sorl.thumbnail.admin import AdminImageMixin

from catalog import models


class MainImageInline(AdminImageMixin, admin.TabularInline):
    model = models.MainImage
    extra = 1
    max_num = 1


class ImagesInline(AdminImageMixin, admin.TabularInline):
    model = models.Images
    extra = 3


@admin.register(models.Item)
class ItemAdmin(admin.ModelAdmin):
    readonly_fields = ['created_at', 'updated_at']

    list_display = (
        models.Item.name.field.name,
        models.Item.is_published.field.name,
        models.Item.image_tmb,
    )

    inlines = (MainImageInline, ImagesInline)

    list_editable = (models.Item.is_published.field.name,)

    list_display_links = (models.Item.name.field.name,)

    filter_horizontal = (models.Item.tags.field.name,)


@admin.register(models.Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = (
        models.Tag.name.field.name,
        models.Tag.is_published.field.name,
    )
    list_editable = (models.Tag.is_published.field.name,)
    list_display_links = (models.Tag.name.field.name,)


@admin.register(models.Category)
class TagCategory(admin.ModelAdmin):
    list_display = (
        models.Category.name.field.name,
        models.Category.is_published.field.name,
    )
    list_editable = (models.Category.is_published.field.name,)
    list_display_links = (models.Category.name.field.name,)
