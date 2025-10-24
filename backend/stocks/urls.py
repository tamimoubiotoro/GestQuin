from django.urls import path
from . import views

urlpatterns = [
    path('produits/', views.ProduitListCreateView.as_view()),
    path('produits/<int:id>/', views.ProduitRetrieveUpdateDestroyView.as_view()),
    path('produits/<int:id>/pdf/', views.produit_pdf),
]