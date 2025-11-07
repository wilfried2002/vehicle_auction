from django.db import models
from auctions.models import Auction
from users.models import CustomUser

class Bid(models.Model):
    auction = models.ForeignKey(Auction, on_delete=models.CASCADE, related_name='bids')
    bidder = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    bid_time = models.DateTimeField(auto_now_add=True)
    is_winning = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-amount', 'bid_time']
    
    def __str__(self):
        return f"Offre de {self.amount} par {self.bidder.username}"