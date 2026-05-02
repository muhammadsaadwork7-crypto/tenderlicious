from django.db import models
from django.contrib.auth import get_user_model
from orders.models import Order

User = get_user_model()

class DeliveryPartner(models.Model):
    VEHICLE_TYPES = (
        ('bike', 'Bike'),
        ('car', 'Car'),
        ('cycle', 'Cycle'),
        ('scooter', 'Scooter'),
    )
    
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('on_leave', 'On Leave'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='delivery_partner')
    vehicle_type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    vehicle_number = models.CharField(max_length=20, unique=True)
    license_number = models.CharField(max_length=30, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='inactive')
    
    total_deliveries = models.IntegerField(default=0)
    rating = models.FloatField(default=0.0, help_text="0-5 star rating")
    
    is_available = models.BooleanField(default=False)
    current_location = models.CharField(max_length=255, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['user__first_name']
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.vehicle_type}"


class Delivery(models.Model):
    DELIVERY_STATUS = (
        ('assigned', 'Assigned'),
        ('picked_up', 'Picked Up'),
        ('in_transit', 'In Transit'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    )
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='delivery')
    delivery_partner = models.ForeignKey(DeliveryPartner, on_delete=models.SET_NULL, null=True, blank=True, related_name='deliveries')
    
    status = models.CharField(max_length=20, choices=DELIVERY_STATUS, default='assigned')
    pickup_time = models.DateTimeField(blank=True, null=True)
    delivery_time = models.DateTimeField(blank=True, null=True)
    
    estimated_arrival = models.DateTimeField(blank=True, null=True)
    actual_location = models.CharField(max_length=255, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Delivery for Order #{self.order.order_number}"
