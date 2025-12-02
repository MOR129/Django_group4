from django.contrib import admin
from .models import Evenement
from .models import Evenement, Categorie

@admin.register(Evenement)
class EvenementAdmin(admin.ModelAdmin):
    list_display = ('titre','date','lieu','capacite','createur', 'statut')
    list_filter = ('date','lieu','statut',)
    search_fields = ('titre','description','lieu')


