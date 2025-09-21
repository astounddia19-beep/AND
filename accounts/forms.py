from django.contrib.auth.forms import UserCreationForm
from .models import User  # Ton modèle personnalisé

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User  # Utilise ton modèle personnalisé
        fields = ("username", "email")  # Ajoute ici les champs que tu veux
