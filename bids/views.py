from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Bid
from auctions.models import Auction

@login_required
def place_bid(request, auction_id):
    auction = get_object_or_404(Auction, id=auction_id)
    
    if request.method == 'POST':
        amount = request.POST.get('amount')
        try:
            amount = float(amount)
            if amount > auction.current_price:
                bid = Bid.objects.create(
                    auction=auction,
                    bidder=request.user,
                    amount=amount
                )
                auction.current_price = amount
                auction.save()
                messages.success(request, 'Votre offre a été placée avec succès!')
            else:
                messages.error(request, 'Votre offre doit être supérieure au prix actuel.')
        except ValueError:
            messages.error(request, 'Montant invalide.')
    
    return render(request, 'auctions/auction_detail.html', {'auction': auction})

def bid_list(request):
    bids = Bid.objects.all().order_by('-bid_time')[:50]
    return render(request, 'bids/bid_list.html', {'bids': bids})