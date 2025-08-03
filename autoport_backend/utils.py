from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError
from django.http import Http404
from rest_framework.exceptions import APIException


def custom_exception_handler(exc, context):
    """
    Custom exception handler for consistent error responses
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)
    
    if response is not None:
        # Customize the error response format
        error_data = {
            'success': False,
            'error': {
                'code': get_error_code(exc),
                'message': get_error_message(exc),
                'details': get_error_details(exc, response)
            }
        }
        response.data = error_data
        return response
    
    # Handle Django-specific exceptions
    if isinstance(exc, ValidationError):
        error_data = {
            'success': False,
            'error': {
                'code': 'VALIDATION_ERROR',
                'message': 'Validation failed',
                'details': exc.message_dict if hasattr(exc, 'message_dict') else {'detail': str(exc)}
            }
        }
        return Response(error_data, status=status.HTTP_400_BAD_REQUEST)
    
    if isinstance(exc, Http404):
        error_data = {
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Resource not found',
                'details': {'detail': 'The requested resource was not found'}
            }
        }
        return Response(error_data, status=status.HTTP_404_NOT_FOUND)
    
    # Handle any other exceptions
    error_data = {
        'success': False,
        'error': {
            'code': 'INTERNAL_ERROR',
            'message': 'An internal server error occurred',
            'details': {'detail': 'Please try again later'}
        }
    }
    return Response(error_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


def get_error_code(exc):
    """Get error code from exception"""
    if hasattr(exc, 'default_code'):
        return exc.default_code.upper()
    elif hasattr(exc, 'status_code'):
        return f'HTTP_{exc.status_code}'
    else:
        return 'UNKNOWN_ERROR'


def get_error_message(exc):
    """Get error message from exception"""
    if hasattr(exc, 'detail'):
        if isinstance(exc.detail, str):
            return exc.detail
        elif isinstance(exc.detail, list):
            return exc.detail[0] if exc.detail else 'An error occurred'
        elif isinstance(exc.detail, dict):
            return next(iter(exc.detail.values()))[0] if exc.detail else 'An error occurred'
    return str(exc)


def get_error_details(exc, response):
    """Get detailed error information"""
    if hasattr(exc, 'detail'):
        if isinstance(exc.detail, dict):
            return exc.detail
        elif isinstance(exc.detail, list):
            return {'detail': exc.detail}
    return response.data if response else {'detail': str(exc)} 