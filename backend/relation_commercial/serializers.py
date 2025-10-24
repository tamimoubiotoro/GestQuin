from rest_framework import serializers
from .models import Client, HistoriqueAchat, Fournisseur, CommandeFournisseur

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = '__all__'

class HistoriqueAchatSerializer(serializers.ModelSerializer):
    class Meta:
        model = HistoriqueAchat
        fields = '__all__'

class FournisseurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fournisseur
        fields = '__all__'

class CommandeFournisseurSerializer(serializers.ModelSerializer):
    class Meta:
        model = CommandeFournisseur
        fields = '__all__'