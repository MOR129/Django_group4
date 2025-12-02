from django.urls import path
from . import views
from .views import admin_dashboard
app_name = 'evenement'

urlpatterns = [
    path('', views.index, name='index'),
    path('events/', views.event_list, name='event_list'),
    path('events/<int:id>/', views.event_detail, name='event_detail'),
    
    # FORMULAIRE AJOUT
    path('events/add/', views.event_create, name='event_create'),
    path('add/', views.event_create, name='event_create'),
    # EDIT / DELETE
    path('events/<int:id>/edit/', views.event_update, name='event_update'),
    path('events/<int:id>/delete/', views.event_delete, name='event_delete'),
    
   path('change-statut/<int:event_id>/<str:new_status>/', views.change_statut, name='change_statut'),

    # Dashboard
    path('dashboard/', views.dashboard_view, name='dashboard'),
     path('inscriptions/', views.liste_inscriptions, name='liste_inscriptions'),
    path('inscription/<int:inscription_id>/valider/', views.valider_inscription, name='valider_inscription'),
    path('inscription/<int:inscription_id>/refuser/', views.refuser_inscription, name='refuser_inscription'),
    
    

    path('valider/<int:evenement_id>/', views.valider_evenement, name='valider_evenement'),
    path('dashboard/', admin_dashboard, name='admin_dashboard'),
  
    
]


