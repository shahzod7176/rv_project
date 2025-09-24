from django.contrib import admin
from django.db.models import F
from apps.models import Table

@admin.register(Table)
class PostAdmin(admin.ModelAdmin):
    list_display = ('name', 'datetime_at', 'views')
    readonly_fields = ('views',)

    def change_view(self, request, object_id, form_url='', extra_context=None):
        Table.objects.filter(pk=object_id).update(views=F('views') + 1)
        return super().change_view(request, object_id, form_url, extra_context)
