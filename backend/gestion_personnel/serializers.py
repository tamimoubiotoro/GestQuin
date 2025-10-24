from rest_framework import serializers
from .models import Employe, Presence, Salaire

class EmployeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employe
        fields = '__all__'

class PresenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Presence
        fields = '__all__'

class SalaireSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salaire
        fields = '__all__'