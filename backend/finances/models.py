from django.db import models
import uuid
from ventes.models import Vente
from stocks.models import Produit

class Facture(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vente = models.ForeignKey(Vente, on_delete=models.CASCADE)
    produits = models.ManyToManyField(Produit)
    numero = models.CharField(max_length=50, unique=True)
    client = models.CharField(max_length=100)
    montant_total = models.DecimalField(max_digits=10, decimal_places=2)
    date_emission = models.DateField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Facture {self.numero} - {self.client}"

class EtatFinancierAnnuel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    annee = models.PositiveIntegerField()
    bilan = models.DecimalField(max_digits=15, decimal_places=2)
    compte_resultat = models.DecimalField(max_digits=15, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)