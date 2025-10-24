from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Facture, EtatFinancierAnnuel
from .serializers import FactureSerializer, EtatFinancierAnnuelSerializer

class FactureListCreateView(generics.ListCreateAPIView):
    queryset = Facture.objects.all()
    serializer_class = FactureSerializer

class FactureRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Facture.objects.all()
    serializer_class = FactureSerializer
    lookup_field = 'id'

class EtatFinancierAnnuelListCreateView(generics.ListCreateAPIView):
    queryset = EtatFinancierAnnuel.objects.all()
    serializer_class = EtatFinancierAnnuelSerializer

class EtatFinancierAnnuelRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = EtatFinancierAnnuel.objects.all()
    serializer_class = EtatFinancierAnnuelSerializer
    lookup_field = 'id'