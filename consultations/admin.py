from django.contrib import admin

from .models import Consultation


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = ("name", "service", "email", "phone", "status", "created_at")
    list_filter = ("status", "service", "created_at")
    search_fields = ("name", "email", "phone")
    readonly_fields = ("created_at",)
