from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class FileUpload(models.Model):
    """
    FileUpload model for handling file uploads
    """
    FILE_TYPE_CHOICES = [
        ('car_image', 'Car Image'),
        ('avatar', 'Avatar'),
        ('document', 'Document'),
    ]
    
    # File information
    file = models.FileField(upload_to='uploads/')
    filename = models.CharField(max_length=255)
    file_type = models.CharField(
        max_length=20,
        choices=FILE_TYPE_CHOICES,
        default='document'
    )
    
    # File metadata
    file_size = models.BigIntegerField(help_text="File size in bytes")
    mime_type = models.CharField(max_length=100)
    
    # Relationships
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='uploads'
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'file_uploads'
        ordering = ['-created_at']
        verbose_name = 'File Upload'
        verbose_name_plural = 'File Uploads'
    
    def __str__(self):
        return f"{self.filename} ({self.file_type})"
    
    @property
    def file_url(self):
        """Return the URL of the uploaded file"""
        return self.file.url if self.file else None
    
    @property
    def formatted_file_size(self):
        """Return formatted file size"""
        size = self.file_size
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
