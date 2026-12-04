from django.db import models

class Filiere(models.Model):
    code = models.CharField(max_length=10, unique=True)
    nom = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.code} - {self.nom}"

class Enseignant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Etudiant(models.Model):
    matricule = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    filiere = models.ForeignKey(Filiere, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.matricule} - {self.prenom} {self.nom}"

class Cours(models.Model):
    code = models.CharField(max_length=10, unique=True)
    intitule = models.CharField(max_length=200)
    enseignant = models.ForeignKey(Enseignant, on_delete=models.SET_NULL, null=True)
    etudiants = models.ManyToManyField(Etudiant, blank=True)

    class Meta:
        verbose_name = "Cours"      
        verbose_name_plural = "Cours"

    def __str__(self):
        return f"{self.code} - {self.intitule}"