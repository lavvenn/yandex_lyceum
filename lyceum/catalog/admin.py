from django.contrib import admin

from catalog import models

# admin.site.register(models.Item)


@admin.register(models.Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'is_published'
    )
    list_editable = ('is_published',)
    list_display_links = ('name',)
