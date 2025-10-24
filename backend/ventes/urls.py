from django.urls import path
from . import views

urlpatterns = [
    path('paniers/', views.PanierListCreateView.as_view()),
    path('paniers/<uuid:id>/', views.PanierRetrieveUpdateDestroyView.as_view()),
    path('panier-items/', views.PanierItemListCreateView.as_view()),
    path('panier-items/<uuid:id>/', views.PanierItemRetrieveUpdateDestroyView.as_view()),
    path('ventes/', views.VenteListCreateView.as_view()),  # Historique des ventes et création
    path('ventes/<uuid:id>/', views.VenteRetrieveView.as_view()),  # Détail d'une vente
]