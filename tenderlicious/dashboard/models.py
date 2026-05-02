from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class DashboardStatistics(models.Model):
    """Store dashboard statistics for performance metrics"""
    
    total_orders = models.IntegerField(default=0)
    total_revenue = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_customers = models.IntegerField(default=0)
    total_deliveries = models.IntegerField(default=0)
    
    daily_orders = models.IntegerField(default=0)
    daily_revenue = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    
    date = models.DateField(auto_now_add=True, unique=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date']
        verbose_name_plural = "Dashboard Statistics"
    
    def __str__(self):
        return f"Statistics for {self.date}"
