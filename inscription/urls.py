from django.urls import path
from . import views
from inscription.views import valider_inscription, refuser_inscription

app_name = 'inscription'
urlpatterns = [
    path('evenement/<int:event_id>/inscrire/', views.inscrire, name='inscrire'),
    path('mes-inscriptions/', views.mes_inscriptions, name='mes_inscriptions'),
    path('inscription/<int:inscription_id>/valider/', valider_inscription, name='valider_inscription'),
    path('inscription/<int:inscription_id>/refuser/', refuser_inscription, name='refuser_inscription'),
           #MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM
    # path("valider/<int:inscription_id>/", views.valider_inscription, name="valider"),
   # path("refuser/<int:inscription_id>/", views.refuser_inscription, name="refuser"),

]
from django.urls import path
from . import views

app_name = "inscription"

urlpatterns = [
    path("liste/", views.mes_inscriptions, name="liste_inscriptions"),
     path("mes-inscriptions/", views.mes_inscriptions, name="mes_inscriptions"),
    path("confirmer/<int:id>/", views.confirmer_inscription, name="confirmer"),
    path("annuler/<int:id>/", views.annuler_inscription, name="annuler"),
    path("inscrire/<int:event_id>/", views.inscrire, name="inscrire"),
    
]
