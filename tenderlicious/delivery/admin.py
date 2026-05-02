from django.contrib import admin
from .models import DeliveryPartner, Delivery

@admin.register(DeliveryPartner)
class DeliveryPartnerAdmin(admin.ModelAdmin):
    list_display = ('user', 'vehicle_type', 'vehicle_number', 'status', 'is_available', 'rating')
    list_filter = ('status', 'vehicle_type', 'is_available')
    search_fields = ('user__username', 'user__email', 'vehicle_number')
    readonly_fields = ('total_deliveries', 'created_at', 'updated_at')

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('order', 'delivery_partner', 'status', 'pickup_time', 'delivery_time')
    list_filter = ('status', 'created_at')
    search_fields = ('order__order_number', 'delivery_partner__user__username')
    readonly_fields = ('created_at', 'updated_at')
