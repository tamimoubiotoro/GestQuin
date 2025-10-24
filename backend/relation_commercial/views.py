from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .models import Client, HistoriqueAchat, Fournisseur, CommandeFournisseur
from .serializers import (
    ClientSerializer, HistoriqueAchatSerializer,
    FournisseurSerializer, CommandeFournisseurSerializer
)

class ClientListCreateView(generics.ListCreateAPIView):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer

class ClientRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Client.objects.all()
    serializer_class = ClientSerializer
    lookup_field = 'id'

class HistoriqueAchatListView(generics.ListAPIView):
    queryset = HistoriqueAchat.objects.all()
    serializer_class = HistoriqueAchatSerializer

class FournisseurListCreateView(generics.ListCreateAPIView):
    queryset = Fournisseur.objects.all()
    serializer_class = FournisseurSerializer

class FournisseurRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Fournisseur.objects.all()
    serializer_class = FournisseurSerializer
    lookup_field = 'id'

class CommandeFournisseurListView(generics.ListAPIView):
    queryset = CommandeFournisseur.objects.all()
    serializer_class = CommandeFournisseurSerializer