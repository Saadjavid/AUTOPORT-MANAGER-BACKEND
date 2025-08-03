from django.contrib import admin
from .models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'year', 'quantity', 'price', 'status', 'country', 'user', 'total_value', 'created_at')
    list_filter = ('status', 'country', 'year', 'created_at')
    search_fields = ('model', 'country', 'user__email')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Car Information', {'fields': ('model', 'year', 'quantity', 'price', 'status', 'country')}),
        ('Media', {'fields': ('image',)}),
        ('User', {'fields': ('user',)}),
        ('Calculated Fields', {'fields': ('total_value',), 'classes': ('collapse',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    readonly_fields = ('total_value', 'created_at', 'updated_at')
