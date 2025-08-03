from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Car, Activity
from .serializers import (
    CarSerializer, CarCreateSerializer, CarUpdateSerializer, CarListSerializer, ActivitySerializer
)


def create_activity(user, action, description, details=None):
    """Helper function to create activity logs"""
    Activity.objects.create(
        user=user,
        action=action,
        description=description,
        details=details or {}
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def activity_list_view(request):
    """
    Get recent activities for the current user
    """
    try:
        # Get query parameters
        limit = int(request.GET.get('limit', 10))
        
        # Get activities for the current user
        activities = Activity.objects.filter(user=request.user)[:limit]
        
        # Serialize data
        serializer = ActivitySerializer(activities, many=True)
        
        return Response({
            'success': True,
            'activities': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching activities',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def car_list_view(request):
    """
    Get list of cars with search and filtering
    """
    try:
        # Get query parameters
        search = request.GET.get('search', '')
        status_filter = request.GET.get('status', '')
        page = int(request.GET.get('page', 1))
        limit = int(request.GET.get('limit', 10))
        
        # Filter cars by user
        cars = Car.objects.filter(user=request.user)
        
        # Apply search filter
        if search:
            cars = cars.filter(
                Q(model__icontains=search) | 
                Q(country__icontains=search)
            )
        
        # Apply status filter
        if status_filter:
            cars = cars.filter(status=status_filter)
        
        # Calculate pagination
        total = cars.count()
        start = (page - 1) * limit
        end = start + limit
        cars = cars[start:end]
        
        # Serialize data
        serializer = CarListSerializer(cars, many=True)
        
        return Response({
            'success': True,
            'cars': serializer.data,
            'total': total,
            'page': page,
            'limit': limit
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching cars',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def car_create_view(request):
    """
    Create a new car
    """
    try:
        serializer = CarCreateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            car = serializer.save()
            car_serializer = CarSerializer(car)
            
            # Create activity log
            create_activity(
                user=request.user,
                action='car_created',
                description=f'Added new car: {car.year} {car.model}',
                details={
                    'car_id': car.id,
                    'model': car.model,
                    'year': car.year,
                    'status': car.status
                }
            )
            
            return Response({
                'success': True,
                'car': car_serializer.data
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Car creation failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while creating car',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def car_detail_view(request, car_id):
    """
    Get car details by ID
    """
    try:
        car = get_object_or_404(Car, id=car_id, user=request.user)
        serializer = CarSerializer(car)
        
        return Response({
            'success': True,
            'car': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Car.DoesNotExist:
        return Response({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Car not found',
                'details': {'detail': 'The requested car was not found'}
            }
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching car details',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def car_update_view(request, car_id):
    """
    Update car details
    """
    try:
        car = get_object_or_404(Car, id=car_id, user=request.user)
        old_status = car.status
        serializer = CarUpdateSerializer(car, data=request.data, context={'request': request})
        
        if serializer.is_valid():
            updated_car = serializer.save()
            car_serializer = CarSerializer(updated_car)
            
            # Create activity log
            action = 'car_status_changed' if old_status != updated_car.status else 'car_updated'
            description = f'Updated car: {updated_car.year} {updated_car.model}'
            
            if old_status != updated_car.status:
                description = f'Changed status of {updated_car.year} {updated_car.model} from {old_status} to {updated_car.status}'
            
            create_activity(
                user=request.user,
                action=action,
                description=description,
                details={
                    'car_id': updated_car.id,
                    'model': updated_car.model,
                    'year': updated_car.year,
                    'old_status': old_status,
                    'new_status': updated_car.status
                }
            )
            
            return Response({
                'success': True,
                'car': car_serializer.data
            }, status=status.HTTP_200_OK)
        else:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Car update failed',
                    'details': serializer.errors
                }
            }, status=status.HTTP_400_BAD_REQUEST)
            
    except Car.DoesNotExist:
        return Response({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Car not found',
                'details': {'detail': 'The requested car was not found'}
            }
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while updating car',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def car_delete_view(request, car_id):
    """
    Delete a car
    """
    try:
        car = get_object_or_404(Car, id=car_id, user=request.user)
        car_details = f'{car.year} {car.model}'
        car.delete()
        
        # Create activity log
        create_activity(
            user=request.user,
            action='car_deleted',
            description=f'Deleted car: {car_details}',
            details={
                'car_id': car_id,
                'model': car.model,
                'year': car.year,
                'status': car.status
            }
        )
        
        return Response({
            'success': True,
            'message': 'Car deleted successfully'
        }, status=status.HTTP_200_OK)
        
    except Car.DoesNotExist:
        return Response({
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Car not found',
                'details': {'detail': 'The requested car was not found'}
            }
        }, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while deleting car',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
