import os
import secrets

from flask import Flask
from flask_caching import Cache
from flask_login import LoginManager

cache = Cache(config={'CACHE_TYPE' : 'SimpleCache'})
login_manager = LoginManager()

def create_app():
    web_app = Flask(__name__)
    
    web_app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
    web_app.config['CACHE_TYPE'] = 'SimpleCache'
    web_app.config['CACHE_DEFAULT_TIMEOUT'] = 300
    
    cache.init_app(web_app)
    
    login_manager.init_app(web_app)
    login_manager.login_view = 'auth.login' 

    from app.controllers.main_routes import main_bp
    from app.controllers.api_routes import api_bp
    from app.controllers.auth_routes import auth_bp
    
    web_app.register_blueprint(main_bp)
    web_app.register_blueprint(api_bp)
    web_app.register_blueprint(auth_bp)
    
    import app.models.user 
    
    return web_app