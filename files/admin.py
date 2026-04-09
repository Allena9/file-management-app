from django.contrib import admin
from .models import UploadedFile


@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ['title', 'file_size_display', 'uploaded_at']
    readonly_fields = ['file_size', 'uploaded_at']
