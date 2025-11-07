from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Review
from vehicles.models import Vehicle

@login_required
def add_review(request, vehicle_id):
    vehicle = get_object_or_404(Vehicle, id=vehicle_id)
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        
        # Vérifier si l'utilisateur a déjà donné son avis
        existing_review = Review.objects.filter(vehicle=vehicle, user=request.user).first()
        if existing_review:
            messages.error(request, 'Vous avez déjà donné votre avis sur ce véhicule.')
        else:
            Review.objects.create(
                vehicle=vehicle,
                user=request.user,
                rating=rating,
                comment=comment
            )
            messages.success(request, 'Votre avis a été ajouté avec succès!')
        
        return redirect('vehicle_detail', pk=vehicle.id)
    
    return render(request, 'reviews/add_review.html', {'vehicle': vehicle})

def review_list(request, vehicle_id=None):
    if vehicle_id:
        vehicle = get_object_or_404(Vehicle, id=vehicle_id)
        reviews = Review.objects.filter(vehicle=vehicle, is_approved=True)
        return render(request, 'reviews/review_list.html', {
            'reviews': reviews,
            'vehicle': vehicle
        })
    else:
        reviews = Review.objects.filter(is_approved=True)
        return render(request, 'reviews/review_list.html', {'reviews': reviews})