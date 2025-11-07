from django.contrib import admin
from .models import Auction

@admin.register(Auction)
class AuctionAdmin(admin.ModelAdmin):
    list_display = ('vehicle', 'start_time', 'end_time', 'current_price', 'status', 'winner')
    list_filter = ('status', 'start_time', 'end_time')
    search_fields = ('vehicle__brand', 'vehicle__model', 'winner__username')
    date_hierarchy = 'start_time'