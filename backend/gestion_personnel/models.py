from django.db import models
import uuid
from django.contrib.auth import get_user_model  # Ajout de l'import

class Employe(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(get_user_model(), on_delete=models.SET_NULL, null=True, blank=True)  # Ajout
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    genre = models.CharField(max_length=20)
    tel_mobile_money = models.CharField(max_length=20)
    poste = models.CharField(max_length=100)
    taux_horaire = models.DecimalField(max_digits=7, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} {self.prenom}"

class Presence(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    date = models.DateField()
    heure_entree = models.TimeField()
    heure_sortie = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def duree_travail(self):
        entree = datetime.combine(self.date, self.heure_entree)
        sortie = datetime.combine(self.date, self.heure_sortie)
        return (sortie - entree).total_seconds() / 3600  # heures

class Salaire(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employe = models.ForeignKey(Employe, on_delete=models.CASCADE)
    mois = models.CharField(max_length=7)  # Format "YYYY-MM"
    heures_travaillees = models.DecimalField(max_digits=5, decimal_places=2)
    conges = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    deduction = models.DecimalField(max_digits=7, decimal_places=2, default=0)
    montant = models.DecimalField(max_digits=10, decimal_places=2)
    paye_par_mobile_money = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def calculer_montant(self):
        montant_base = self.heures_travaillees * self.employe.taux_horaire
        montant_final = montant_base - self.deduction
        return montant_final