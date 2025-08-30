from flask import Blueprint, request, jsonify
import pyotp
import time

mfa_bp = Blueprint('mfa', __name__)

# In-memory storage for user MFA secrets (for demonstration purposes)
mfa_secrets = {}

@mfa_bp.route('/api/auth/mfa/setup', methods=['POST'])
def setup_mfa():
    user_id = request.json.get('user_id')
    if not user_id:
        return jsonify({'error': 'User ID is required'}), 400

    # Generate a new MFA secret for the user
    secret = pyotp.random_base32()
    mfa_secrets[user_id] = secret

    # Generate a provisioning URI for the user
    totp = pyotp.TOTP(secret)
    provisioning_uri = totp.provisioning_uri(name=user_id, issuer_name='ZTNA Simulation System')

    return jsonify({'secret': secret, 'provisioning_uri': provisioning_uri}), 200

@mfa_bp.route('/api/auth/mfa/verify', methods=['POST'])
def verify_mfa():
    user_id = request.json.get('user_id')
    token = request.json.get('token')

    if not user_id or not token:
        return jsonify({'error': 'User ID and token are required'}), 400

    secret = mfa_secrets.get(user_id)
    if not secret:
        return jsonify({'error': 'MFA not set up for this user'}), 400

    # Verify the token
    totp = pyotp.TOTP(secret)
    if totp.verify(token):
        return jsonify({'message': 'MFA verification successful'}), 200
    else:
        return jsonify({'error': 'Invalid token'}), 400

@mfa_bp.route('/api/auth/mfa/refresh', methods=['POST'])
def refresh_mfa():
    user_id = request.json.get('user_id')
    if not user_id:
        return jsonify({'error': 'User ID is required'}), 400

    # Regenerate the MFA secret
    secret = pyotp.random_base32()
    mfa_secrets[user_id] = secret

    return jsonify({'message': 'MFA secret refreshed successfully'}), 200