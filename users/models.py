from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import RegexValidator


class CustomUser(AbstractUser):
    """
    Custom User model for AutoPort Manager
    """
    ROLE_CHOICES = [
        ('Manager', 'Manager'),
        ('Admin', 'Admin'),
        ('User', 'User'),
    ]
    
    # Additional fields
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='User'
    )
    company = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        validators=[
            RegexValidator(
                regex=r'^\+?1?\d{9,15}$',
                message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
            )
        ]
    )
    avatar_url = models.URLField(
        max_length=500,
        blank=True,
        null=True
    )
    
    # Override email field to make it unique
    email = models.EmailField(
        unique=True,
        verbose_name='email address'
    )
    
    # Override username field to make it optional
    username = models.CharField(
        max_length=150,
        unique=True,
        blank=True,
        null=True
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Use email as the username field
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        db_table = 'users'
    
    def __str__(self):
        return self.email
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip()
    
    def get_short_name(self):
        return self.first_name
    
    @property
    def full_name(self):
        return self.get_full_name()
