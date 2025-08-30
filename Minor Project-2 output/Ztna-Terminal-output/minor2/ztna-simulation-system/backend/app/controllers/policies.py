from flask import Blueprint, request, jsonify
from app.models.policies import Policy
from app.utils.logging import log_activity

policies_bp = Blueprint('policies', __name__)

@policies_bp.route('/api/policies', methods=['GET'])
def get_policies():
    policies = Policy.query.all()
    return jsonify([policy.to_dict() for policy in policies]), 200

@policies_bp.route('/api/policies', methods=['POST'])
def create_policy():
    data = request.json
    new_policy = Policy(**data)
    new_policy.save()
    log_activity(f"Policy created: {new_policy.id}")
    return jsonify(new_policy.to_dict()), 201

@policies_bp.route('/api/policies/enforce', methods=['POST'])
def enforce_policy():
    data = request.json
    policy_id = data.get('policy_id')
    # Logic to enforce the policy goes here
    log_activity(f"Policy enforced: {policy_id}")
    return jsonify({"message": "Policy enforced successfully"}), 200