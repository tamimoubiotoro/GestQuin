from django.urls import path
from . import views

urlpatterns = [
    path('employes/', views.EmployeListCreateView.as_view()),
    path('employes/<uuid:id>/', views.EmployeRetrieveUpdateDestroyView.as_view()),
    path('presences/', views.PresenceListCreateView.as_view()),
    path('presences/<uuid:id>/', views.PresenceRetrieveUpdateDestroyView.as_view()),
    path('salaires/', views.SalaireListCreateView.as_view()),
    path('salaires/<uuid:id>/', views.SalaireRetrieveUpdateDestroyView.as_view()),
]