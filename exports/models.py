from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth import get_user_model
from cars.models import Car

User = get_user_model()


class Export(models.Model):
    """
    Export model for managing export operations
    """
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    
    SHIPPING_METHOD_CHOICES = [
        ('Sea', 'Sea'),
        ('Air', 'Air'),
        ('Land', 'Land'),
    ]
    
    # Basic export information
    destination_country = models.CharField(max_length=100)
    shipping_method = models.CharField(
        max_length=10,
        choices=SHIPPING_METHOD_CHOICES,
        default='Sea'
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )
    
    # Dates
    expected_delivery_date = models.DateField(
        blank=True,
        null=True
    )
    
    # Tracking and notes
    tracking_number = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )
    notes = models.TextField(
        blank=True,
        null=True
    )
    
    # Relationships
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='exports'
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'exports'
        ordering = ['-created_at']
        verbose_name = 'Export'
        verbose_name_plural = 'Exports'
    
    def __str__(self):
        return f"Export to {self.destination_country} - {self.status}"
    
    @property
    def total_items(self):
        """Return total number of items in this export"""
        return self.export_items.count()
    
    @property
    def total_value(self):
        """Return total value of all items in this export"""
        return sum(item.total_value for item in self.export_items.all())


class ExportItem(models.Model):
    """
    ExportItem model for individual items in an export
    """
    # Relationships
    export = models.ForeignKey(
        Export,
        on_delete=models.CASCADE,
        related_name='export_items'
    )
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name='export_items'
    )
    
    # Quantity for this export
    quantity = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1, message="Quantity must be at least 1")]
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'export_items'
        verbose_name = 'Export Item'
        verbose_name_plural = 'Export Items'
        unique_together = ['export', 'car']
    
    def __str__(self):
        return f"{self.car} - Qty: {self.quantity}"
    
    @property
    def total_value(self):
        """Return total value for this item"""
        return self.quantity * self.car.price
