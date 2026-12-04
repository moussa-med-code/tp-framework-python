from django.contrib import admin
from .models import Filiere, Enseignant, Etudiant, Cours

admin.site.register(Filiere)
admin.site.register(Enseignant)
admin.site.register(Etudiant)
admin.site.register(Cours)