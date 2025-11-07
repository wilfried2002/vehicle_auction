from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Vehicle

def vehicle_list(request):
    vehicles = Vehicle.objects.filter(is_approved=True)
    return render(request, 'vehicles/vehicle_list.html', {'vehicles': vehicles})

def vehicle_detail(request, pk):
    vehicle = get_object_or_404(Vehicle, pk=pk, is_approved=True)
    return render(request, 'vehicles/vehicle_detail.html', {'vehicle': vehicle})

@login_required
def add_vehicle(request):
    if request.user.user_type != 'seller':
        messages.error(request, 'Seuls les vendeurs peuvent ajouter des véhicules.')
        return redirect('home')
    
    # Implémentation temporaire simple
    if request.method == 'POST':
        # Logique temporaire - à compléter plus tard
        messages.success(request, 'Véhicule ajouté avec succès! En attente de validation.')
        return redirect('vehicle_list')
    
    return render(request, 'vehicles/add_vehicle.html')