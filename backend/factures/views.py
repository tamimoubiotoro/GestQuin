from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Facture
from .serializers import FactureSerializer

class FactureListCreateView(generics.ListCreateAPIView):
    queryset = Facture.objects.all()
    serializer_class = FactureSerializer

class FactureRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Facture.objects.all()
    serializer_class = FactureSerializer
    lookup_field = 'id'