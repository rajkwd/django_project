from django.contrib import admin
from .models import Car, Booking, Contact

# Register your models here.

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'model', 'year', 'price_per_day', 'available', 'created_at']
    list_filter = ['brand', 'available', 'year']
    search_fields = ['name', 'brand', 'model']
    list_editable = ['available']

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'car', 'pick_up_date', 'return_date', 'total_price', 'status', 'created_at']
    list_filter = ['status', 'pick_up_date', 'created_at']
    search_fields = ['user__username', 'car__name', 'pick_up_location']
    readonly_fields = ['created_at']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'replied', 'created_at']
    list_filter = ['replied', 'created_at']
    search_fields = ['name', 'email', 'phone']
    list_editable = ['replied']
