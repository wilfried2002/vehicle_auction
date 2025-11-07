from django.urls import path
from . import views

urlpatterns = [
    path('', views.review_list, name='review_list'),
    path('vehicle/<int:vehicle_id>/', views.review_list, name='vehicle_reviews'),
    path('add/<int:vehicle_id>/', views.add_review, name='add_review'),
]