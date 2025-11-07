from django.contrib import admin
from .models import Bid

@admin.register(Bid)
class BidAdmin(admin.ModelAdmin):
    list_display = ('auction', 'bidder', 'amount', 'bid_time', 'is_winning')
    list_filter = ('bid_time', 'is_winning')
    search_fields = ('bidder__username', 'auction__vehicle__brand')
    date_hierarchy = 'bid_time'