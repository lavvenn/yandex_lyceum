__all__ = ()

from django.contrib import admin

from feedback.models import Author, Feedback, StatusLog


class AuthorInline(admin.StackedInline):
    model = Author
    can_delete = False
    readonly_fields = ('name', 'mail')
    verbose_name_plural = 'Автор'


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    readonly_fields = ('created_on', 'text', 'author')

    inlines = [AuthorInline]

    def delete_model(self, request, obj):
        if hasattr(obj, 'author') and obj.author:
            obj.author.delete()

        obj.delete()

    def save_model(self, request, obj, form, change):
        if change:
            old_obj = Feedback.objects.get(pk=obj.pk)
            if old_obj.status != obj.status:
                StatusLog.objects.create(
                    user=request.user,
                    from_status=old_obj.status,
                    to=obj.status,
                    feedback=obj,
                )

        super().save_model(request, obj, form, change)


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'mail', 'feedback')

    def has_delete_permission(self, request, obj=None):
        if obj and obj.feedback is not None:
            return False

        return super().has_delete_permission(request, obj)
