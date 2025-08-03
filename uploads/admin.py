from django.contrib import admin
from .models import FileUpload


@admin.register(FileUpload)
class FileUploadAdmin(admin.ModelAdmin):
    list_display = ('filename', 'file_type', 'user', 'formatted_file_size', 'created_at')
    list_filter = ('file_type', 'created_at')
    search_fields = ('filename', 'user__email')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('File Information', {'fields': ('file', 'filename', 'file_type')}),
        ('File Metadata', {'fields': ('file_size', 'mime_type', 'formatted_file_size')}),
        ('User', {'fields': ('user',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    readonly_fields = ('filename', 'file_size', 'mime_type', 'formatted_file_size', 'created_at', 'updated_at')
