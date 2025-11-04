__all__ = ()

from django.contrib import admin

from feedback.models import Feedback, StatusLog


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    readonly_fields = ('name', 'created_on', 'text', 'mail')

    def save_model(self, request, obj, form, change):
        if change:
            old_obj = Feedback.objects.get(pk=obj.pk)
            if old_obj.status != obj.status:
                StatusLog.objects.create(
                    user=request.user,
                    from_status=old_obj.status,
                    to_status=obj.status,
                    feedback=obj,
                )

        super().save_model(request, obj, form, change)
