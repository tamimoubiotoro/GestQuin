from rest_framework import serializers
from .models import Facture, EtatFinancierAnnuel

class FactureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Facture
        fields = '__all__'

class EtatFinancierAnnuelSerializer(serializers.ModelSerializer):
    class Meta:
        model = EtatFinancierAnnuel
        fields = '__all__'