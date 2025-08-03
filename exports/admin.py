from django.contrib import admin
from .models import Export, ExportItem


class ExportItemInline(admin.TabularInline):
    model = ExportItem
    extra = 1
    fields = ('car', 'quantity')


@admin.register(Export)
class ExportAdmin(admin.ModelAdmin):
    list_display = ('destination_country', 'shipping_method', 'status', 'user', 'total_items', 'total_value', 'created_at')
    list_filter = ('status', 'shipping_method', 'created_at')
    search_fields = ('destination_country', 'tracking_number', 'user__email')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Export Information', {'fields': ('destination_country', 'shipping_method', 'status')}),
        ('Dates', {'fields': ('expected_delivery_date',)}),
        ('Tracking', {'fields': ('tracking_number', 'notes')}),
        ('User', {'fields': ('user',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    readonly_fields = ('created_at', 'updated_at')
    inlines = [ExportItemInline]


@admin.register(ExportItem)
class ExportItemAdmin(admin.ModelAdmin):
    list_display = ('export', 'car', 'quantity', 'total_value', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('export__destination_country', 'car__model')
    ordering = ('-created_at',)
