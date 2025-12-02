from django.db import models
from django.conf import settings

class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom


class Evenement(models.Model):

    # Choix catégorie
    CATEGORIE_CHOICES = [
        ('conference', 'Conférence'),
        ('atelier', 'Atelier'),
        ('formation', 'Formation'),
        ('sport', 'Sport'),
        ('culture', 'Culture'),
        ('autre', 'Autre'),
    ]

    titre = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    heure = models.TimeField(blank=True, null=True)
    lieu = models.CharField(max_length=200)
    capacite = models.PositiveIntegerField(default=100)
    categorie = models.CharField(max_length=20, choices=CATEGORIE_CHOICES, default='autre')

    image = models.ImageField(upload_to='events/', blank=True, null=True)

    createur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # Choix statut
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('valide', 'Validé'),
        ('refuse', 'Refusé'),
    ]

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en_attente'
    )

    def __str__(self):
        return self.titre

    def places_restantes(self):
        return max(0, self.capacite - self.inscription_set.count())
