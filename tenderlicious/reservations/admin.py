from django.contrib import admin
from .models import Table, Reservation

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ('table_number', 'capacity', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('table_number', 'description')

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('user', 'table', 'reservation_date', 'reservation_time', 'number_of_guests', 'status')
    list_filter = ('status', 'reservation_date', 'created_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')
