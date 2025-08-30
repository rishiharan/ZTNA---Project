from flask import current_app
import requests

class FortiSphereIntegration:
    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.api_key = api_key

    def enforce_policy(self, policy_id, device_id):
        url = f"{self.base_url}/api/policies/enforce"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "policy_id": policy_id,
            "device_id": device_id
        }
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code != 200:
            current_app.logger.error(f"Failed to enforce policy: {response.text}")
            return None
        return response.json()

    def terminate_device(self, device_id):
        url = f"{self.base_url}/api/devices/terminate"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        payload = {
            "device_id": device_id
        }
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code != 200:
            current_app.logger.error(f"Failed to terminate device: {response.text}")
            return None
        return response.json()