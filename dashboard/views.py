from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Sum, Count, Avg
from django.utils import timezone
from datetime import datetime, timedelta
from cars.models import Car
from exports.models import Export
from .serializers import DashboardStatsSerializer, AnalyticsSerializer, SearchResultSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats_view(request):
    """
    Get dashboard statistics
    """
    try:
        # Get user's cars
        cars = Car.objects.filter(user=request.user)
        
        # Calculate basic stats
        total_cars = cars.aggregate(total=Sum('quantity'))['total'] or 0
        ready_for_export = cars.filter(status='Ready for Export').aggregate(total=Sum('quantity'))['total'] or 0
        in_transit = cars.filter(status='In Transit').aggregate(total=Sum('quantity'))['total'] or 0
        imported = cars.filter(status='Imported').aggregate(total=Sum('quantity'))['total'] or 0
        total_value = cars.aggregate(total=Sum('total_value'))['total'] or 0
        average_price = cars.aggregate(avg=Avg('price'))['avg'] or 0
        unique_models = cars.values('model').distinct().count()
        countries = cars.values('country').distinct().count()
        
        # Mock monthly sales data (in real app, this would come from actual sales data)
        monthly_sales = [65, 78, 90, 81, 56, 55, 40, 45, 60, 75, 85, 95]
        
        # Inventory status for charts
        inventory_status = [
            {'name': 'Imported', 'value': imported, 'color': '#10B981'},
            {'name': 'In Transit', 'value': in_transit, 'color': '#F59E0B'},
            {'name': 'Ready for Export', 'value': ready_for_export, 'color': '#3B82F6'},
        ]
        
        stats_data = {
            'total_cars': total_cars,
            'ready_for_export': ready_for_export,
            'in_transit': in_transit,
            'imported': imported,
            'total_value': total_value,
            'average_price': average_price,
            'unique_models': unique_models,
            'countries': countries,
            'monthly_sales': monthly_sales,
            'inventory_status': inventory_status
        }
        
        serializer = DashboardStatsSerializer(stats_data)
        
        return Response({
            'success': True,
            'stats': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching dashboard stats',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def analytics_view(request):
    """
    Get analytics data
    """
    try:
        # Get query parameters
        period = request.GET.get('period', 'monthly')
        start_date = request.GET.get('startDate')
        end_date = request.GET.get('endDate')
        
        # Get user's cars and exports
        cars = Car.objects.filter(user=request.user)
        exports = Export.objects.filter(user=request.user)
        
        # Mock sales trend data (in real app, this would be calculated from actual data)
        sales_trend = [
            {
                'date': '2024-01-01',
                'value': 25000,
                'quantity': 5
            },
            {
                'date': '2024-01-02',
                'value': 30000,
                'quantity': 6
            }
        ]
        
        # Top models by quantity
        top_models = cars.values('model').annotate(
            quantity=Sum('quantity'),
            value=Sum('total_value')
        ).order_by('-quantity')[:5]
        
        # Top countries by quantity
        top_countries = cars.values('country').annotate(
            quantity=Sum('quantity'),
            value=Sum('total_value')
        ).order_by('-quantity')[:5]
        
        analytics_data = {
            'sales_trend': sales_trend,
            'top_models': list(top_models),
            'top_countries': list(top_countries)
        }
        
        serializer = AnalyticsSerializer(analytics_data)
        
        return Response({
            'success': True,
            'analytics': serializer.data
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while fetching analytics',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def search_view(request):
    """
    Search across cars, exports, and users
    """
    try:
        query = request.GET.get('q', '')
        search_type = request.GET.get('type', 'all')
        
        if not query:
            return Response({
                'success': False,
                'error': {
                    'code': 'VALIDATION_ERROR',
                    'message': 'Search query is required',
                    'details': {'detail': 'Please provide a search query'}
                }
            }, status=status.HTTP_400_BAD_REQUEST)
        
        results = []
        
        # Search cars
        if search_type in ['all', 'cars']:
            cars = Car.objects.filter(
                user=request.user,
                model__icontains=query
            )[:5]
            
            for car in cars:
                results.append({
                    'type': 'car',
                    'id': car.id,
                    'title': f"{car.year} {car.model}",
                    'description': f"{car.quantity} units from {car.country}",
                    'url': f"/dashboard/cars/{car.id}"
                })
        
        # Search exports
        if search_type in ['all', 'exports']:
            exports = Export.objects.filter(
                user=request.user,
                destination_country__icontains=query
            )[:5]
            
            for export in exports:
                results.append({
                    'type': 'export',
                    'id': export.id,
                    'title': f"Export to {export.destination_country}",
                    'description': f"Status: {export.status}",
                    'url': f"/dashboard/exports/{export.id}"
                })
        
        return Response({
            'success': True,
            'results': results,
            'total': len(results)
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response({
            'success': False,
            'error': {
                'code': 'INTERNAL_ERROR',
                'message': 'An error occurred while searching',
                'details': {'detail': str(e)}
            }
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
