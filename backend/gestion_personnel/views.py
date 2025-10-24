from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Employe, Presence, Salaire
from .serializers import EmployeSerializer, PresenceSerializer, SalaireSerializer

class EmployeListCreateView(generics.ListCreateAPIView):
    queryset = Employe.objects.all()
    serializer_class = EmployeSerializer

class EmployeRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employe.objects.all()
    serializer_class = EmployeSerializer
    lookup_field = 'id'

class PresenceListCreateView(generics.ListCreateAPIView):
    queryset = Presence.objects.all()
    serializer_class = PresenceSerializer

class PresenceRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Presence.objects.all()
    serializer_class = PresenceSerializer
    lookup_field = 'id'

class SalaireListCreateView(generics.ListCreateAPIView):
    queryset = Salaire.objects.all()
    serializer_class = SalaireSerializer

class SalaireRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Salaire.objects.all()
    serializer_class = SalaireSerializer
    lookup_field = 'id'