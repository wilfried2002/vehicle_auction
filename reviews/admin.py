from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('vehicle', 'user', 'rating', 'created_at', 'is_approved')
    list_filter = ('rating', 'created_at', 'is_approved')
    search_fields = ('vehicle__brand', 'user__username', 'comment')
    date_hierarchy = 'created_at'