from flask import Flask


def create_app():
    app = Flask(__name__, template_folder='../templates')
    app.config['SECRET_KEY'] = 'dev'

    app.json.ensure_ascii = False
    app.config['RESTFUL_JSON'] = {'ensure_ascii': False}

    from app.routes_web import web_bp
    from app.routes_api import api_bp

    app.register_blueprint(web_bp)
    app.register_blueprint(api_bp, url_prefix='/api')

    return app
