from flask import Blueprint, request, jsonify
from app.models.devices import Device
from app.utils.logging import log_activity
from app.utils.error_handling import handle_error

devices_bp = Blueprint('devices', __name__)

@devices_bp.route('/api/devices', methods=['GET'])
def get_devices():
    try:
        devices = Device.query.all()
        return jsonify([device.to_dict() for device in devices]), 200
    except Exception as e:
        return handle_error(e)

@devices_bp.route('/api/devices/terminate', methods=['POST'])
def terminate_device():
    data = request.get_json()
    device_id = data.get('device_id')
    
    try:
        device = Device.query.get(device_id)
        if not device:
            return jsonify({'message': 'Device not found'}), 404
        
        device.terminate()  # Assuming terminate is a method in the Device model
        log_activity(f'Device {device_id} terminated.')
        return jsonify({'message': 'Device terminated successfully'}), 200
    except Exception as e:
        return handle_error(e)