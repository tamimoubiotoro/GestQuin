from rest_framework import serializers
from .models import Panier, PanierItem, Vente

class PanierItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = PanierItem
        fields = '__all__'

class PanierSerializer(serializers.ModelSerializer):
    items = PanierItemSerializer(many=True, read_only=True)
    class Meta:
        model = Panier
        fields = ['id', 'created_at', 'items']

class VenteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vente
        fields = '__all__'