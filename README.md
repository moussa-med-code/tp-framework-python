# Framework bases sur Python

Projet regroupant les travaux pratiques du cours **Frameworks bases sur Python**.
Il couvre trois frameworks web : **Django** (TP2), **Flask** (TP3) et **FastAPI** (TP4), avec les enonces et rapports (TP1, TP2, TP3, TP4).

## Structure du depot

```
.
├── TP1/
│   └── TP 1 Framework Python.pdf
├── TP2/
│   ├── TP 2 Framework Python.pdf
│   └── projet_universite/          # Application Django
│       ├── manage.py
│       ├── gestion/                # Application de gestion universitaire
│       └── universite/             # Configuration du projet Django
├── TP3/
    ├── TP 3 Framework Python.pdf
│   └── projet_gestion_salles_cours/  # Application Flask + Flask-RESTful
│       ├── run.py
│       ├── requirements.txt
│       ├── app/
│       └── templates/
└── TP4/
    ├── TP 4 Framework Python.pdf
    └── main.py                       # API FastAPI
```

> Les dossiers `venv/` et la base locale `db.sqlite3` ne sont pas versionnes (voir `.gitignore`).

## TP2 - Gestion universitaire (Django)

Application Django de gestion d'une universite avec les modeles suivants :

- `Filiere` : code, nom
- `Enseignant` : nom, prenom, email
- `Etudiant` : matricule, nom, prenom, email, filiere
- `Cours` : code, intitule, enseignant, etudiants (ManyToMany)

Fonctionnalites :

- Interface d'administration Django pour gerer tous les modeles.
- Vue web listant les cours (`/cours/`) avec optimisation des requetes via `select_related`.

### Lancer le projet

```bash
cd TP2/projet_universite
python -m venv venv
venv\Scripts\activate        # Windows
pip install django
python manage.py migrate
python manage.py runserver
```

- Application web : http://127.0.0.1:8000/cours/
- Administration : http://127.0.0.1:8000/admin/

## TP3 - Gestion des salles de cours (Flask + Flask-RESTful)

Application Flask organisée en Blueprints, exposant a la fois une interface web et une API REST.

- Donnees en memoire (liste `SALLES` dans `app/models.py`).
- Interface web : `/salles` (rendu du template `salles.html`).

### API REST (prefixe `/api`)

| Methode | Endpoint            | Description                        |
|---------|---------------------|------------------------------------|
| GET     | `/api/salles`       | Lister toutes les salles           |
| POST    | `/api/salles`       | Creer une nouvelle salle           |
| GET     | `/api/salles/<id>`  | Consulter une salle specifique     |

Exemple de creation de salle :

```bash
curl -X POST http://127.0.0.1:5000/api/salles ^
  -H "Content-Type: application/json" ^
  -d "{\"code\": \"C303\", \"capacite\": 40, \"batiment\": \"C\"}"
```

### Lancer le projet

```bash
cd TP3/projet_gestion_salles_cours
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python run.py
```

- Interface web : http://127.0.0.1:5000/salles
- API : http://127.0.0.1:5000/api/salles

## TP4 - Gestion des notes (FastAPI)

API REST de gestion des etudiants, modules et notes, construite avec **FastAPI** et validee par **Pydantic**.

- Donnees en memoire (dictionnaires `db_etudiants`, `db_modules`, liste `db_notes`).
- Documentation interactive generee automatiquement (Swagger / ReDoc).

### Endpoints

| Methode | Endpoint                      | Description                         |
|---------|-------------------------------|-------------------------------------|
| POST    | `/etudiants/`                 | Creer un etudiant                   |
| GET     | `/etudiants/`                 | Lister les etudiants                |
| GET     | `/etudiants/{etudiant_id}/notes` | Lister les notes d'un etudiant  |
| POST    | `/modules/`                   | Creer un module                     |
| GET     | `/modules/`                   | Lister les modules                  |
| POST    | `/notes/`                     | Ajouter une note (0 a 20)           |

Exemple de creation d'un etudiant :

```bash
curl -X POST http://127.0.0.1:8000/etudiants/ ^
  -H "Content-Type: application/json" ^
  -d "{\"id\": 1, \"nom\": \"Dupont\", \"prenom\": \"Marie\"}"
```

### Lancer le projet

```bash
cd TP4
python -m venv venv
venv\Scripts\activate        # Windows
pip install fastapi uvicorn
uvicorn main:app --reload
```

- API : http://127.0.0.1:8000
- Documentation Swagger : http://127.0.0.1:8000/docs
- Documentation ReDoc : http://127.0.0.1:8000/redoc

## Prerequis

- Python 3.x
- Django (TP2)
- Flask et Flask-RESTful (TP3)
- FastAPI, Uvicorn et Pydantic (TP4)
