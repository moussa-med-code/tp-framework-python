from flask import Blueprint, request
from flask_restful import Api, Resource

from app.models import SALLES

api_bp = Blueprint('api', __name__)
api = Api(api_bp)

class SalleListResource(Resource):
    def get(self):
        """Lister toutes les salles"""
        return {"salles": SALLES}, 200

    def post(self):
        """Créer une nouvelle salle"""
        data = request.get_json()

        # Validation basique
        if not data or 'code' not in data or 'capacite' not in data:
            return {"erreur": "Données manquantes (code, capacite)"}, 400

        if int(data['capacite']) <= 0:
            return {"erreur": "La capacité doit être supérieure à 0"}, 400

        # Vérification de l'unicité du code
        if any(s['code'] == data['code'] for s in SALLES):
            return {"erreur": "Une salle avec ce code existe déjà"}, 409

        nouvelle_salle = {
            "id": len(SALLES) + 1,
            "code": data['code'],
            "capacite": int(data['capacite']),
            "batiment": data.get('batiment', 'Inconnu'),
            "disponible": data.get('disponible', True)
        }
        SALLES.append(nouvelle_salle)
        return nouvelle_salle, 201


class SalleResource(Resource):
    def get(self, salle_id):
        """Consulter une salle spécifique"""
        salle = next((s for s in SALLES if s['id'] == salle_id), None)
        if salle:
            return salle, 200
        return {"erreur": "Salle non trouvée"}, 404


api.add_resource(SalleListResource, '/salles')
api.add_resource(SalleResource, '/salles/<int:salle_id>')
