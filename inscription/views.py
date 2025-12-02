from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Inscription
from evenement.models import Evenement

@login_required
def inscrire(request, event_id):
    event = get_object_or_404(Evenement, id=event_id)
    if event.inscriptions.count() >= event.capacite:
        messages.error(request, "Capacité atteinte.")
        return redirect('evenement:event_detail', id=event_id)
    insc, created = Inscription.objects.get_or_create(user=request.user, evenement=event)
    if created:
        messages.success(request, "Inscription confirmée ✅")
    else:
        messages.info(request, "Vous êtes déjà inscrit.")
    return redirect('inscription:mes_inscriptions')

@login_required
def mes_inscriptions(request):
    inscriptions = request.user.inscriptions.select_related('evenement')
    return render(request, 'inscription/mes_inscriptions.html', {'inscriptions': inscriptions})

from django.shortcuts import get_object_or_404, redirect
from inscription.models import Inscription

def valider_inscription(request, inscription_id):
    inscription = get_object_or_404(Inscription, id=inscription_id)
    inscription.statut = 'valide'
    inscription.save()
    return redirect('inscription_list')  # ou la page que tu veux
    messages.success(request, "Inscription validée avec succès.")
    return redirect("dashboard")   # ou une autre page

def refuser_inscription(request, inscription_id):
    inscription = get_object_or_404(Inscription, id=inscription_id)
    inscription.statut = 'refuse'
    inscription.save()
    return redirect('inscription_list')
      #MMMMMMMMMMMMMMMMMMMMMMMMMM
   # messages.error(request, "Inscription refusée.")
   # return redirect("dashboard")



   
from .models import Inscription
from django.contrib import messages

def confirmer_inscription(request, id):
    inscription = get_object_or_404(Inscription, id=id)
    inscription.statut = "confirme"
    inscription.save()
    messages.success(request, "Inscription confirmée avec succès !")
    return redirect("inscription:liste_inscriptions")


def annuler_inscription(request, id):
    inscription = get_object_or_404(Inscription, id=id)
    inscription.statut = "annule"
    inscription.save()
    messages.warning(request, "Inscription annulée.")
    return redirect("inscription:liste_inscriptions")
