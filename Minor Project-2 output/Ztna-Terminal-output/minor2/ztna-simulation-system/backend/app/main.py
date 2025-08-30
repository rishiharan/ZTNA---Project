from flask import Flask
from flask_cors import CORS
from app.auth import jwt
from app.controllers import devices, policies, topology
from app.utils.logging import setup_logging

def create_app():
    app = Flask(__name__)
    CORS(app)

    app.config.from_object('config.Config')

    setup_logging()

    jwt.init_app(app)

    app.register_blueprint(devices.bp)
    app.register_blueprint(policies.bp)
    app.register_blueprint(topology.bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)