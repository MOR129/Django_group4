from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Utilisateur

@admin.register(Utilisateur)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('Infos supplémentaires', {'fields':('telephone','adresse')}),)
    list_display = ('username','email','is_staff')
