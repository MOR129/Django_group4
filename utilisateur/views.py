from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import authenticate
from .forms import RegistrationForm, LoginForm


def register_view(request):
    """Affiche le formulaire d'inscription et crée un nouvel utilisateur."""
    
    # Si l'utilisateur est déjà connecté → inutile d'afficher le formulaire
    if request.user.is_authenticated:
        messages.info(request, "Vous êtes déjà connecté.")
        return redirect('evenement:index')

    form = RegistrationForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Compte créé avec succès 🎉")
            return redirect('evenement:index')
        else:
            messages.error(request, "Veuillez corriger les erreurs du formulaire.")

    return render(request, 'utilisateur/register.html', {"form": form})


def login_view(request):
    """Gère l'authentification d'un utilisateur."""
    
    # Empêche un utilisateur déjà connecté d'aller sur la page login
    if request.user.is_authenticated:
        messages.info(request, "Vous êtes déjà connecté en tan que mor.")
        return redirect('evenement:index')

    form = LoginForm(request, data=request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bienvenue {user.username} 👋")
            return redirect('evenement:index')
        else:
            messages.error(request, "Identifiants incorrects.")

    return render(request, 'utilisateur/login.html', {"form": form})


@login_required
def logout_view(request):
    """Déconnecte l'utilisateur."""
    logout(request)
    messages.info(request, "Vous avez été déconnecté en tan que mor.")
    return redirect('evenement:index')


@login_required
def profile_view(request):
    """Affiche le profil de l'utilisateur connecté."""
    return render(request, 'utilisateur/profile.html')



from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def profile_view(request):
    return render(request, 'utilisateur/profile.html')

@login_required
def edit_profile_view(request):
    # Code pour modifier le profil
    return render(request, 'utilisateur/edit_profile.html')

@login_required
def password_change_view(request):
    # Code pour changer le mot de passe
    return render(request, 'utilisateur/password_change.html')
    return render(request, 'utilisateur/edit_profile.html', {'form': form})


