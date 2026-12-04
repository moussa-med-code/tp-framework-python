from django.shortcuts import render
from .models import Cours, Etudiant

def liste_cours(request):
    # On récupère tous les cours, et on utilise select_related pour optimiser la requête SQL (pour l'enseignant)
    cours = Cours.objects.select_related('enseignant').all()
    return render(request, 'gestion/liste_cours.html', {'cours': cours})