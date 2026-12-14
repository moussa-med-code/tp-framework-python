from fastapi import FastAPI, APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List

app = FastAPI(
    title="API Gestion des Notes",
    description="API de TP pour la gestion des étudiants, modules et notes.",
    version="1.0.0"
)

# ==========================================
# SCHÉMAS DE VALIDATION (PYDANTIC)
# ==========================================
class EtudiantBase(BaseModel):
    nom: str = Field(..., min_length=2, description="Nom de l'étudiant")
    prenom: str = Field(..., min_length=2, description="Prénom de l'étudiant")

class EtudiantCreate(EtudiantBase):
    id: int = Field(..., gt=0, description="Identifiant unique de l'étudiant")

class EtudiantResponse(EtudiantBase):
    id: int

class ModuleBase(BaseModel):
    code: str = Field(..., min_length=3, description="Code du module (ex: INFO101)")
    nom: str = Field(..., description="Nom du module")

class ModuleCreate(ModuleBase):
    pass

class NoteCreate(BaseModel):
    etudiant_id: int = Field(..., gt=0)
    code_module: str
    valeur: float = Field(..., ge=0, le=20, description="Note comprise entre 0 et 20")

class NoteResponse(NoteCreate):
    id: int

# ==========================================
# "BASE DE DONNÉES" EN MÉMOIRE
# ==========================================
db_etudiants = {}
db_modules = {}
db_notes = []
note_id_counter = 1

# ==========================================
# DÉPENDANCES
# ==========================================
def get_etudiant_ou_404(etudiant_id: int):
    if etudiant_id not in db_etudiants:
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    return db_etudiants[etudiant_id]

# ==========================================
# ROUTEURS
# ==========================================
router_etudiants = APIRouter(prefix="/etudiants", tags=["Étudiants"])
router_modules = APIRouter(prefix="/modules", tags=["Modules"])
router_notes = APIRouter(prefix="/notes", tags=["Notes"])

# --- ROUTES ÉTUDIANTS ---
@router_etudiants.post("/", response_model=EtudiantResponse, status_code=201)
def creer_etudiant(etudiant: EtudiantCreate):
    if etudiant.id in db_etudiants:
        raise HTTPException(status_code=400, detail="Cet ID étudiant existe déjà")
    db_etudiants[etudiant.id] = etudiant
    return etudiant

@router_etudiants.get("/", response_model=List[EtudiantResponse])
def lister_etudiants():
    return list(db_etudiants.values())

# --- ROUTES MODULES ---
@router_modules.post("/", response_model=ModuleBase, status_code=201)
def creer_module(module: ModuleCreate):
    if module.code in db_modules:
        raise HTTPException(status_code=400, detail="Ce code module existe déjà")
    db_modules[module.code] = module
    return module

@router_modules.get("/", response_model=List[ModuleBase])
def lister_modules():
    return list(db_modules.values())

# --- ROUTES NOTES ---
@router_notes.post("/", response_model=NoteResponse, status_code=201)
def ajouter_note(note: NoteCreate, etudiant: EtudiantResponse = Depends(get_etudiant_ou_404)):
    global note_id_counter
    if note.code_module not in db_modules:
        raise HTTPException(status_code=404, detail="Module non trouvé")
    
    nouvelle_note = NoteResponse(
        id=note_id_counter,
        etudiant_id=note.etudiant_id,
        code_module=note.code_module,
        valeur=note.valeur
    )
    db_notes.append(nouvelle_note)
    note_id_counter += 1
    return nouvelle_note

# Route imbriquée : notes d'un étudiant spécifique
@router_etudiants.get("/{etudiant_id}/notes", response_model=List[NoteResponse], tags=["Notes"])
def lister_notes_etudiant(etudiant: EtudiantResponse = Depends(get_etudiant_ou_404)):
    notes = [n for n in db_notes if n.etudiant_id == etudiant.id]
    return notes

# Inclusion des routeurs dans l'application principale
app.include_router(router_etudiants)
app.include_router(router_modules)
app.include_router(router_notes)