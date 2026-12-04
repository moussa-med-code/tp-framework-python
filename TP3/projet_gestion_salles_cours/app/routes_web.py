from flask import Blueprint, render_template

from app.models import SALLES

web_bp = Blueprint('web', __name__)


@web_bp.route('/salles')
def liste_salles():
    return render_template('salles.html', salles=SALLES)
