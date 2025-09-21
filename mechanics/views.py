# mechanics/views.py
from django.http import HttpResponse
def index(request): return HttpResponse("Liste des mécaniciens (bientôt)")
