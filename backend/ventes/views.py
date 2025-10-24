from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Panier, PanierItem, Vente
from .serializers import PanierSerializer, PanierItemSerializer, VenteSerializer

class PanierListCreateView(generics.ListCreateAPIView):
    queryset = Panier.objects.all()
    serializer_class = PanierSerializer

class PanierRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Panier.objects.all()
    serializer_class = PanierSerializer
    lookup_field = 'id'

class PanierItemListCreateView(generics.ListCreateAPIView):
    queryset = PanierItem.objects.all()
    serializer_class = PanierItemSerializer

class PanierItemRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PanierItem.objects.all()
    serializer_class = PanierItemSerializer
    lookup_field = 'id'

class VenteListCreateView(generics.ListCreateAPIView):
    queryset = Vente.objects.all()
    serializer_class = VenteSerializer

class VenteRetrieveView(generics.RetrieveAPIView):
    queryset = Vente.objects.all()
    serializer_class = VenteSerializer
    lookup_field = 'id'