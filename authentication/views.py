from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import logout
from .serializers import LoginSerializer, RegisterSerializer, LogoutSerializer, UserSerializer
from cars.models import Activity


def create_activity(user, action, description, details=None):
    """Helper function to create activity logs"""
    Activity.objects.create(
        user=user,
        action=action,
        description=description,
        details=details or {}
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """
    User login endpoint
    """
    try:
        serializer = LoginSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, created = Token.objects.get_or_create(user=user)
            
            user_data = UserSerializer(user).data
            
            return Response({
                'success': True,
                'user': user_data,
                'token': token.key
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Invalid credentials',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred during login',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    """
    User registration endpoint
    """
    try:
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, created = Token.objects.get_or_create(user=user)
            
            user_data = UserSerializer(user).data
            
            # Create activity log for new user registration
            create_activity(
                user=user,
                action='user_registered',
                description='New user registered',
                details={
                    'user_id': user.id,
                    'email': user.email
                }
            )
            
            return Response({
                'success': True,
                'user': user_data,
                'token': token.key
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Registration failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred during registration',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def logout_view(request):
    """
    User logout endpoint
    """
    try:
        # Delete the token
        if hasattr(request.user, 'auth_token'):
            request.user.auth_token.delete()
        
        # Logout the user
        logout(request)
        
        return Response({
            'success': True,
            'message': 'Successfully logged out'
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred during logout',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
