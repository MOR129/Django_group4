from django.db import models
from django.conf import settings
from evenement.models import Evenement
from django.contrib.auth import get_user_model


User = get_user_model()
class Inscription(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='inscriptions')
    evenement = models.ForeignKey(Evenement, on_delete=models.CASCADE, related_name='inscriptions')
    date_inscription = models.DateTimeField(auto_now_add=True)
    
  # STATUT_CHOICES = [
       # ('attente', 'En attente'),
         #('confirme', 'confirme'),
         #('annule', 'annule'),
 #]
   
   # inscription/models.py
    #MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM

    # statut = models.CharField(max_length=10, choices=STATUT_CHOICES, default='attente')

    # def __str__(self):
       #  return f"{self.utilisateur} -> {self.evenement} ({self.statut})"
    class Meta:
        unique_together = ('user','evenement')
        ordering = ('-date_inscription',)

    def __str__(self):
        return f"{self.user.username} → {self.evenement.titre}"
    
    
    # inscription/models.py

from django.db import models
from django.conf import settings
from evenement.models import Evenement

STATUT_CHOICES = [
    ('attente', 'En attente'),
    ('confirme', 'Confirmée'),
    ('annule', 'Annulée'),
]

class Inscription(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    evenement = models.ForeignKey(Evenement, on_delete=models.CASCADE)
    date_inscription = models.DateTimeField(auto_now_add=True)

    statut = models.CharField(
        max_length=10,
        choices=STATUT_CHOICES,
        default='attente'
    )

    class Meta:
        unique_together = ('user', 'evenement')
        ordering = ('-date_inscription',)

    def __str__(self):
        return f"{self.user} -> {self.evenement} ({self.get_statut_display()})"

    
    
