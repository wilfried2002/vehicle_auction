from django.contrib import admin
from .models import Vehicle, VehicleImage

class VehicleImageInline(admin.TabularInline):
    model = VehicleImage
    extra = 1

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'price', 'seller', 'is_approved')
    list_filter = ('vehicle_type', 'fuel_type', 'year', 'is_approved')
    search_fields = ('brand', 'model', 'seller__username')
    inlines = [VehicleImageInline]

@admin.register(VehicleImage)
class VehicleImageAdmin(admin.ModelAdmin):
    list_display = ('vehicle', 'image', 'is_main', 'uploaded_at')
    list_filter = ('is_main', 'uploaded_at')