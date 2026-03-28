from django.contrib import admin

from apps.leads.models import ContactQuery

# Register your models here.
@admin.register(ContactQuery)
class ContactQueryAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "subject", "created_at", "is_read"]
    list_filter = ["created_at", "is_read"]