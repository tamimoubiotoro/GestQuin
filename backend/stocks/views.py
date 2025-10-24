from django.shortcuts import render
from rest_framework import generics
from .models import Produit
from .serializers import ProduitSerializer
from django.http import HttpResponse
from reportlab.pdfgen import canvas

class ProduitListCreateView(generics.ListCreateAPIView):
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer

class ProduitRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer
    lookup_field = 'id'

def produit_pdf(request, id):
    produit = Produit.objects.get(id=id)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="produit_{produit.id}.pdf"'
    p = canvas.Canvas(response)
    p.drawString(100, 800, f"Nom : {produit.nom}")
    p.drawString(100, 780, f"Description : {produit.description}")
    p.drawString(100, 760, f"Quantité : {produit.quantite}")
    p.drawString(100, 740, f"Prix unitaire : {produit.prix_unitaire} €")
    p.save()
    return response
