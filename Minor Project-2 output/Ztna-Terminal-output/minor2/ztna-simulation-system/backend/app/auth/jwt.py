from datetime import datetime, timedelta
import jwt
from flask import current_app, request, jsonify
from functools import wraps

def create_access_token(identity, expires_delta=None):
    if expires_delta is None:
        expires_delta = timedelta(days=1)
    expire = datetime.utcnow() + expires_delta
    token = jwt.encode({'sub': identity, 'exp': expire}, current_app.config['JWT_SECRET_KEY'], algorithm='HS256')
    return token

def create_refresh_token(identity):
    token = jwt.encode({'sub': identity}, current_app.config['JWT_SECRET_KEY'], algorithm='HS256')
    return token

def jwt_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        if 'Authorization' in request.headers:
            token = request.headers['Authorization'].split(" ")[1]
        if not token:
            return jsonify({'msg': 'Missing token'}), 401
        try:
            jwt.decode(token, current_app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            return jsonify({'msg': 'Token has expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'msg': 'Invalid token'}), 401
        return f(*args, **kwargs)
    return decorated