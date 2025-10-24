from django.urls import path
from . import views

urlpatterns = [
    path('factures/', views.FactureListCreateView.as_view()),
    path('factures/<uuid:id>/', views.FactureRetrieveUpdateDestroyView.as_view()),
    path('etats-annuels/', views.EtatFinancierAnnuelListCreateView.as_view()),
    path('etats-annuels/<uuid:id>/', views.EtatFinancierAnnuelRetrieveUpdateDestroyView.as_view()),
]