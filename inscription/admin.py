from django.contrib import admin
from .models import Inscription

@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ('user','evenement','date_inscription')
    search_fields = ('user__username','evenement__titre')
