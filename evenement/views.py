from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model
from django.db.models import Count
from .models import Evenement
from .forms import EvenementForm
from inscription.models import Inscription

from django.contrib import messages
from django.core.mail import send_mail


def index(request):
    events = Evenement.objects.filter().order_by('date')[:6]
    return render(request, 'evenement/index.html', {'events': events})

def event_list(request):
    events = Evenement.objects.all().order_by('date','heure')
    return render(request, 'evenement/event_list.html', {'events': events})

def event_detail(request, id):
    event = get_object_or_404(Evenement, id=id)
    return render(request, 'evenement/event_detail.html', {'event': event})

@login_required
def event_create(request):
    if request.method == 'POST':
        form = EvenementForm(request.POST, request.FILES)
        if form.is_valid():
            e = form.save(commit=False)
            e.createur = request.user
            e.save()
            return redirect('evenement:event_list')
    else:
        form = EvenementForm()
    return render(request, 'evenement/event_form.html', {'form': form, 'title': 'Ajouter un événement'})

@login_required
def event_update(request, id):
    event = get_object_or_404(Evenement, id=id)
    if request.method == 'POST':
        form = EvenementForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            return redirect('evenement:event_detail', id=id)
    else:
        form = EvenementForm(instance=event)
    return render(request, 'evenement/event_form.html', {'form': form, 'title': "Modifier l'événement"})

@login_required
def event_delete(request, id):
    event = get_object_or_404(Evenement, id=id)
    if request.method == 'POST':
        event.delete()
        return redirect('evenement:event_list')
    return render(request, 'evenement/event_confirm_delete.html', {'event': event})

# Dashboard (staff only)
def is_staff(user):
    return user.is_staff or user.is_superuser

@login_required
@user_passes_test(is_staff)
def dashboard_view(request):
    User = get_user_model()
    total_users = User.objects.count()
    total_events = Evenement.objects.count()
    total_inscriptions = Inscription.objects.count()
    data_qs = Inscription.objects.values('evenement__titre').annotate(total=Count('id')).order_by('-total')
    labels = [row['evenement__titre'] for row in data_qs]
    values = [row['total'] for row in data_qs]
    return render(request, 'evenement/dashboard.html', {
        'total_users': total_users,'total_events': total_events,'total_inscriptions': total_inscriptions,
    
        'labels': labels, 'values': values
        
        
    })

from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import Evenement

def change_statut(request, event_id, new_status):
    event = get_object_or_404(Evenement, id=event_id)

    if new_status in ['attente', 'valide']:
        event.statut = new_status
        event.save()
        messages.success(request, f"Statut modifié : {event.statut}")

    return redirect('evenement:dashboard')

from django.shortcuts import get_object_or_404, redirect
from inscription.models import Inscription

def valider_inscription(request, inscription_id):
    inscription = get_object_or_404(Inscription, id=inscription_id)
    inscription.statut = "valide"
    inscription.save()
    return redirect('liste_inscriptions')


def refuser_inscription(request, inscription_id):
    inscription = get_object_or_404(Inscription, id=inscription_id)
    inscription.statut = "attente"  # ou "refuse" si tu veux
    inscription.save()
    return redirect('liste_inscriptions')
def liste_inscriptions(request):
    inscriptions = Inscription.objects.all()
    return render(request, 'evenement/liste_inscriptions.html', {'inscriptions': inscriptions})

from django.shortcuts import render
from django.contrib.auth import get_user_model
from evenement.models import Evenement
from inscription.models import Inscription

def admin_dashboard(request):
    User = get_user_model()

    total_events = Evenement.objects.count()
    total_users = User.objects.count()
    total_inscriptions = Inscription.objects.count()

    events_valides = Evenement.objects.filter(status="valide").count()
    events_attente = Evenement.objects.filter(status="attente").count()

    context = {
        "total_events": total_events,
        "total_users": total_users,
        "total_inscriptions": total_inscriptions,
        "events_valides": events_valides,
        "events_attente": events_attente,
    }

    return render(request, "admin/dashboard.html", context)


# evenement/views.py

def valider_evenement(request, evenement_id):
    if not request.user.is_staff:
        messages.error(request, "Vous n'avez pas la permission.")
        return redirect('evenement:dashboard')

    evenement = get_object_or_404(Evenement, id=evenement_id)
    evenement.statut = 'valide'
    evenement.save()
    return redirect("dashboard_admin")  # change le nom si besoin

    # Envoyer un email de validation à l'utilisateur qui a créé l'événement
    send_mail(
        subject="Validation de votre événement",
        message=f"Bonjour {evenement.created_by.username},\n\nVotre événement '{evenement.titre}' a été validé par l'administrateur.",
        from_email="no-reply@evenements.com",
        recipient_list=[evenement.created_by.email],
        fail_silently=False,
    )

    messages.success(request, f"L'événement '{evenement.titre}' a été validé.")
    return redirect('evenement:dashboard')


from django.shortcuts import redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from .models import Evenement

@staff_member_required
def valider_evenement(request, event_id):
    event = get_object_or_404(Evenement, id=event_id)
    event.statut = "valide"
    event.save()
    return redirect("dashboard_admin")  # change le nom si besoin

@staff_member_required
def refuser_evenement(request, event_id):
    event = get_object_or_404(Evenement, id=event_id)
    event.statut = "refuse"
    event.save()
    return redirect("dashboard_admin")




