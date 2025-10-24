from django.urls import path
from . import views

urlpatterns = [
    path('factures/', views.FactureListCreateView.as_view()),
    path('factures/<uuid:id>/', views.FactureRetrieveUpdateDestroyView.as_view()),
]