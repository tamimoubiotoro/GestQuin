from django.urls import path
from . import views

urlpatterns = [
    path('clients/', views.ClientListCreateView.as_view()),
    path('clients/<uuid:id>/', views.ClientRetrieveUpdateDestroyView.as_view()),
    path('clients/historique/', views.HistoriqueAchatListView.as_view()),
    path('fournisseurs/', views.FournisseurListCreateView.as_view()),
    path('fournisseurs/<uuid:id>/', views.FournisseurRetrieveUpdateDestroyView.as_view()),
    path('fournisseurs/commandes/', views.CommandeFournisseurListView.as_view()),
]