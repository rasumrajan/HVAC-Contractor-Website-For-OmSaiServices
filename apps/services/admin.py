from django.contrib import admin

# Register your models here.
from .models import ProcessMenu, ProcessDetail, ProcessPoint, ServiceLocation


class ProcessPointInline(admin.TabularInline):
    model = ProcessPoint
    extra = 1


class ProcessDetailAdmin(admin.ModelAdmin):
    inlines = [ProcessPointInline]


admin.site.register(ProcessMenu)
admin.site.register(ProcessDetail, ProcessDetailAdmin)
admin.site.register(ServiceLocation)