from django.db import models
from django.utils import timezone
from vehicles.models import Vehicle
from users.models import CustomUser

class Auction(models.Model):
    STATUS_CHOICES = (
        ('upcoming', 'À venir'),
        ('active', 'En cours'),
        ('ended', 'Terminée'),
        ('cancelled', 'Annulée'),
    )
    
    vehicle = models.OneToOneField(Vehicle, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    current_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    winner = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Enchère pour {self.vehicle}"
    
    @property
    def is_active(self):
        now = timezone.now()
        return self.start_time <= now <= self.end_time and self.status == 'active'
    
    class Meta:
        ordering = ['-start_time']