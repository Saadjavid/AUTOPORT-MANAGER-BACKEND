from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import (
    ChangePasswordSerializer,
    EmailPreferencesSerializer,
    SystemPreferencesSerializer,
    AccountSettingsSummarySerializer
)
from .models import EmailPreferences, SystemPreferences

User = get_user_model()

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password_view(request):
    """
    Change user password
    """
    try:
        serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
        
        if serializer.is_valid():
            user = request.user
            user.set_password(serializer.validated_data['new_password'])
            user.save()
            
            return Response({
                'success': True,
                'message': 'Password changed successfully'
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Password change failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while changing password',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def email_preferences_view(request):
    """
    Get or update email preferences
    """
    try:
        user = request.user
        
        # Get or create email preferences
        email_prefs, created = EmailPreferences.objects.get_or_create(user=user)
        
        if request.method == 'GET':
            serializer = EmailPreferencesSerializer(email_prefs)
            return Response({
                'success': True,
                'email_preferences': serializer.data
            }, status=status.HTTP_200_OK)
        
        elif request.method == 'PUT':
            serializer = EmailPreferencesSerializer(email_prefs, data=request.data, partial=True)
            
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'success': True,
                    'email_preferences': serializer.data,
                    'message': 'Email preferences updated successfully'
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'success': False,
                    'error': {
                        'code': 'VALIDATION_ERROR',
                        'message': 'Email preferences update failed',
                        'details': serializer.errors
                    }
                }, status=status.HTTP_400_BAD_REQUEST)
                
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while processing email preferences',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def system_preferences_view(request):
    """
    Get or update system preferences
    """
    try:
        user = request.user
        
        # Get or create system preferences
        system_prefs, created = SystemPreferences.objects.get_or_create(user=user)
        
        if request.method == 'GET':
            serializer = SystemPreferencesSerializer(system_prefs)
            return Response({
                'success': True,
                'system_preferences': serializer.data
            }, status=status.HTTP_200_OK)
        
        elif request.method == 'PUT':
            serializer = SystemPreferencesSerializer(system_prefs, data=request.data, partial=True)
            
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'success': True,
                    'system_preferences': serializer.data,
                    'message': 'System preferences updated successfully'
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'success': False,
                    'error': {
                        'code': 'VALIDATION_ERROR',
                        'message': 'System preferences update failed',
                        'details': serializer.errors
                    }
                }, status=status.HTTP_400_BAD_REQUEST)
                
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while processing system preferences',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def account_settings_summary_view(request):
    """
    Get summary of all account settings
    """
    try:
        user = request.user
        
        # Get or create preferences
        email_prefs, _ = EmailPreferences.objects.get_or_create(user=user)
        system_prefs, _ = SystemPreferences.objects.get_or_create(user=user)
        
        data = {
            'email_preferences': EmailPreferencesSerializer(email_prefs).data,
            'system_preferences': SystemPreferencesSerializer(system_prefs).data
        }
        
        return Response({
            'success': True,
            'account_settings': data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching account settings',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
