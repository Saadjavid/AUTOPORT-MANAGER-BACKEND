from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import FileUploadSerializer


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def file_upload_view(request):
    """
    Upload a file
    """
    try:
        serializer = FileUploadSerializer(data=request.data, context={'request': request})
        
        if serializer.is_valid():
            file_upload = serializer.save()
            
            return Response({
                'success': True,
                'url': file_upload.file_url,
                'filename': file_upload.filename
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'File upload failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while uploading file',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
