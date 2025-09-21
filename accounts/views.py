from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from .forms import CustomUserCreationForm  # <-- Utilise ton formulaire basé sur accounts.User

# --- INSCRIPTION ---
def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)  # ← Formulaire lié à ton modèle personnalisé
        if form.is_valid():
            user = form.save()
            login(request, user)  # Connexion auto après création
            return redirect("/")  # Redirige vers l'accueil ou 'home'
        else:
            print(form.errors)
    else:
        form = CustomUserCreationForm()
    return render(request, "accounts/signup.html", {"form": form})

# --- CONNEXION ---
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("/")  # Redirige vers l'accueil
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})

# --- PROFIL UTILISATEUR ---
def profile(request):
    return render(request, "accounts/profile.html")
