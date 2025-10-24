from rest_framework import serializers
from .models import Produit, Categorie

class CategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categorie
        fields = '__all__'

class ProduitSerializer(serializers.ModelSerializer):
    # Ce champ va afficher le nom de la catégorie au lieu de son ID
    categorie_nom = serializers.CharField(source='categorie.nom', read_only=True)

    class Meta:
        model = Produit
        fields = ['id', 'nom', 'description', 'quantite', 'prix_unitaire', 'date_ajout', 'categorie', 'categorie_nom']