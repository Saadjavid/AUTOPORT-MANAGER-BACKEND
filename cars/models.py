from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth import get_user_model

User = get_user_model()


class Activity(models.Model):
    """
    Activity model to track user actions in the system
    """
    ACTION_CHOICES = [
        ('car_created', 'Car Created'),
        ('car_updated', 'Car Updated'),
        ('car_deleted', 'Car Deleted'),
        ('car_status_changed', 'Car Status Changed'),
        ('export_created', 'Export Created'),
        ('export_completed', 'Export Completed'),
        ('user_registered', 'User Registered'),
        ('profile_updated', 'Profile Updated'),
    ]
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='activities'
    )
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    description = models.CharField(max_length=255)
    details = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'activities'
        ordering = ['-created_at']
        verbose_name = 'Activity'
        verbose_name_plural = 'Activities'
    
    def __str__(self):
        return f"{self.user.username} - {self.get_action_display()} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"


class Car(models.Model):
    """
    Car model for inventory management
    """
    STATUS_CHOICES = [
        ('Imported', 'Imported'),
        ('In Transit', 'In Transit'),
        ('Ready for Export', 'Ready for Export'),
    ]
    
    # Basic car information
    model = models.CharField(max_length=255)
    year = models.IntegerField(
        validators=[
            MinValueValidator(1900, message="Year must be 1900 or later"),
            MaxValueValidator(2030, message="Year cannot be in the future")
        ]
    )
    quantity = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1, message="Quantity must be at least 1")]
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01, message="Price must be greater than 0")]
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Imported'
    )
    country = models.CharField(max_length=100)
    
    # Image and media
    image = models.URLField(
        max_length=500,
        blank=True,
        null=True
    )
    
    # Computed field for total value
    total_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        editable=False
    )
    
    # Relationships
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='cars'
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'cars'
        ordering = ['-created_at']
        verbose_name = 'Car'
        verbose_name_plural = 'Cars'
    
    def __str__(self):
        return f"{self.year} {self.model}"
    
    def save(self, *args, **kwargs):
        # Calculate total value before saving
        self.total_value = self.quantity * self.price
        super().save(*args, **kwargs)
    
    @property
    def formatted_price(self):
        """Return formatted price"""
        return f"${self.price:,.2f}"
    
    @property
    def formatted_total_value(self):
        """Return formatted total value"""
        return f"${self.total_value:,.2f}"
