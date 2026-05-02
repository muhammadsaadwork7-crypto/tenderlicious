from django.contrib import admin
from .models import DashboardStatistics

@admin.register(DashboardStatistics)
class DashboardStatisticsAdmin(admin.ModelAdmin):
    list_display = ('date', 'total_orders', 'total_revenue', 'total_customers', 'daily_orders', 'daily_revenue')
    list_filter = ('date',)
    readonly_fields = ('date', 'updated_at')
