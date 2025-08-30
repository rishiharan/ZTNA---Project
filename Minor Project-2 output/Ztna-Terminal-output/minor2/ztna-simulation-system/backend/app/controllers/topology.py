from flask import Blueprint, jsonify
from app.services.eve_ng_client import EveNGClient

topology_bp = Blueprint('topology', __name__)

@topology_bp.route('/api/topology', methods=['GET'])
def get_topology():
    try:
        client = EveNGClient()
        topology_data = client.get_topology()
        return jsonify(topology_data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@topology_bp.route('/api/topology/refresh', methods=['POST'])
def refresh_topology():
    try:
        client = EveNGClient()
        client.refresh_topology()
        return jsonify({"message": "Topology refreshed successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500