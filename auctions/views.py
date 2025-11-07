from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Auction

def auction_list(request):
    now = timezone.now()
    active_auctions = Auction.objects.filter(
        start_time__lte=now, 
        end_time__gte=now, 
        status='active'
    )
    upcoming_auctions = Auction.objects.filter(
        start_time__gt=now,
        status='upcoming'
    )
    ended_auctions = Auction.objects.filter(
        end_time__lt=now,
        status='ended'
    )
    
    return render(request, 'auctions/auction_list.html', {
        'active_auctions': active_auctions,
        'upcoming_auctions': upcoming_auctions,
        'ended_auctions': ended_auctions,
    })

def auction_detail(request, pk):
    auction = get_object_or_404(Auction, pk=pk)
    bids = auction.bids.all().order_by('-amount')[:10]
    
    return render(request, 'auctions/auction_detail.html', {
        'auction': auction,
        'bids': bids,
    })