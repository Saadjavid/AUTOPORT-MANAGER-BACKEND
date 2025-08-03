from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .serializers import UserProfileSerializer, UserProfileUpdateSerializer
from cars.models import Activity


def create_activity(user, action, description, details=None):
    """Helper function to create activity logs"""
    Activity.objects.create(
        user=user,
        action=action,
        description=description,
        details=details or {}
    )


# Create your views here.


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile_view(request):
    """
    Get user profile
    """
    try:
        serializer = UserProfileSerializer(request.user)
        
        return Response({
            'success': True,
            'user': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching user profile',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def user_profile_update_view(request):
    """
    Update user profile
    """
    try:
        serializer = UserProfileUpdateSerializer(request.user, data=request.data, context={'request': request})
        
        if serializer.is_valid():
            updated_user = serializer.save()
            user_serializer = UserProfileSerializer(updated_user)
            
            # Create activity log
            create_activity(
                user=request.user,
                action='profile_updated',
                description='Updated profile information',
                details={
                    'user_id': updated_user.id,
                    'email': updated_user.email
                }
            )
            
            return Response({
                'success': True,
                'user': user_serializer.data
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Profile update failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while updating user profile',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
