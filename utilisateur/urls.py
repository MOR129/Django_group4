"""
URLs pour la gestion des utilisateurs :
 - Inscription
 - Connexion
 - Déconnexion
 - Profil utilisateur
"""

from django.urls import path
from . import views

app_name = "utilisateur"

urlpatterns = [
    # Authentification
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    # Création de compte
    path("register/", views.register_view, name="register"),

    # Profil
    path("profile/", views.profile_view, name="profile"),
    
    path('profile/edit/', views.edit_profile_view, name='edit_profile'),
    path('profile/password/', views.password_change_view, name='password_change'),
]
