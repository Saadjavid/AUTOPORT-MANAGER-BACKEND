from rest_framework import serializers
from .models import FileUpload
import os


class FileUploadSerializer(serializers.ModelSerializer):
    """Serializer for file uploads"""
    file_url = serializers.ReadOnlyField()
    formatted_file_size = serializers.ReadOnlyField()
    
    class Meta:
        model = FileUpload
        fields = [
            'id', 'file', 'filename', 'file_type', 'file_size',
            'mime_type', 'file_url', 'formatted_file_size',
            'created_at'
        ]
        read_only_fields = ['id', 'filename', 'file_size', 'mime_type', 'created_at']
    
    def create(self, validated_data):
        file_obj = validated_data['file']
        
        # Set filename
        validated_data['filename'] = file_obj.name
        
        # Set file size
        validated_data['file_size'] = file_obj.size
        
        # Set MIME type
        validated_data['mime_type'] = file_obj.content_type
        
        # Set user
        validated_data['user'] = self.context['request'].user
        
        return super().create(validated_data)
    
    def validate_file(self, value):
        """Validate uploaded file"""
        # Check file size (max 10MB)
        max_size = 10 * 1024 * 1024  # 10MB
        if value.size > max_size:
            raise serializers.ValidationError("File size must be less than 10MB.")
        
        # Check file type
        allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'application/pdf']
        if value.content_type not in allowed_types:
            raise serializers.ValidationError("Only JPEG, PNG, GIF, and PDF files are allowed.")
        
        return value 