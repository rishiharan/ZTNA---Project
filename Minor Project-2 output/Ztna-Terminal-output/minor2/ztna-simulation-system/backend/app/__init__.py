from flask import Flask
from .auth import auth_bp
from .controllers.devices import devices_bp
from .controllers.policies import policies_bp
from .controllers.topology import topology_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    app.register_blueprint(auth_bp)
    app.register_blueprint(devices_bp)
    app.register_blueprint(policies_bp)
    app.register_blueprint(topology_bp)

    return app