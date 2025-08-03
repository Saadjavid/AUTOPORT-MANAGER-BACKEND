from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Export, ExportItem
from .serializers import (
    ExportSerializer, ExportCreateSerializer, ExportUpdateSerializer,
    ExportStatusUpdateSerializer, ExportItemSerializer
)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def export_list_view(request):
    """
    Get list of exports with filtering
    """
    try:
        # Get query parameters
        status_filter = request.GET.get('status', '')
        page = int(request.GET.get('page', 1))
        limit = int(request.GET.get('limit', 10))
        
        # Filter exports by user
        exports = Export.objects.filter(user=request.user)
        
        # Apply status filter
        if status_filter:
            exports = exports.filter(status=status_filter)
        
        # Calculate pagination
        total = exports.count()
        start = (page - 1) * limit
        end = start + limit
        exports = exports[start:end]
        
        # Serialize data
        serializer = ExportSerializer(exports, many=True)
        
        return Response({
            'success': True,
            'exports': serializer.data,
            'total': total,
            'page': page,
            'limit': limit
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching exports',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def export_create_view(request):
    """
    Create a new export
    """
    try:
        serializer = ExportCreateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            export = serializer.save()
            export_serializer = ExportSerializer(export)
            
            return Response({
                'success': True,
                'export': export_serializer.data
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Export creation failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while creating export',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def export_detail_view(request, export_id):
    """
    Get export details by ID
    """
    try:
        export = get_object_or_404(Export, id=export_id, user=request.user)
        serializer = ExportSerializer(export)
        
        return Response({
            'success': True,
            'export': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Export.DoesNotExist:
        return Response({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Export not found',
                'details': {'detail': 'The requested export was not found'}
            }
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching export details',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def export_update_view(request, export_id):
    """
    Update export details
    """
    try:
        export = get_object_or_404(Export, id=export_id, user=request.user)
        serializer = ExportUpdateSerializer(export, data=request.data, context={'request': request})
        
        if serializer.is_valid():
            updated_export = serializer.save()
            export_serializer = ExportSerializer(updated_export)
            
            return Response({
                'success': True,
                'export': export_serializer.data
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Export update failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Export.DoesNotExist:
        return Response({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Export not found',
                'details': {'detail': 'The requested export was not found'}
            }
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while updating export',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def export_status_update_view(request, export_id):
    """
    Update export status
    """
    try:
        export = get_object_or_404(Export, id=export_id, user=request.user)
        serializer = ExportStatusUpdateSerializer(export, data=request.data, context={'request': request})
        
        if serializer.is_valid():
            updated_export = serializer.save()
            export_serializer = ExportSerializer(updated_export)
            
            return Response({
                'success': True,
                'export': export_serializer.data
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Status update failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Export.DoesNotExist:
        return Response({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Export not found',
                'details': {'detail': 'The requested export was not found'}
            }
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while updating export status',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def export_delete_view(request, export_id):
    """
    Delete an export
    """
    try:
        export = get_object_or_404(Export, id=export_id, user=request.user)
        export.delete()
        
        return Response({
            'success': True,
            'message': 'Export deleted successfully'
        }, status=status.HTTP_200_OK)
        
    except Export.DoesNotExist:
        return Response({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Export not found',
                'details': {'detail': 'The requested export was not found'}
            }
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while deleting export',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
