from django.urls import path
from . import views

urlpatterns = [
    path('cours/', views.liste_cours, name='liste_cours'),
]