from requests import Session

class EVE_NG_Client:
    def __init__(self, base_url, username, password):
        self.base_url = base_url
        self.session = Session()
        self.session.auth = (username, password)
        self.session.headers.update({'Content-Type': 'application/json'})
        self.login()

    def login(self):
        response = self.session.post(f"{self.base_url}/login")
        response.raise_for_status()

    def get_topology(self):
        response = self.session.get(f"{self.base_url}/topology")
        response.raise_for_status()
        return response.json()

    def get_devices(self):
        response = self.session.get(f"{self.base_url}/devices")
        response.raise_for_status()
        return response.json()

    def terminate_device(self, device_id):
        response = self.session.post(f"{self.base_url}/devices/{device_id}/terminate")
        response.raise_for_status()
        return response.json()

    def create_snapshot(self, node_id):
        response = self.session.post(f"{self.base_url}/nodes/{node_id}/snapshot")
        response.raise_for_status()
        return response.json()

    def delete_snapshot(self, node_id, snapshot_id):
        response = self.session.delete(f"{self.base_url}/nodes/{node_id}/snapshots/{snapshot_id}")
        response.raise_for_status()
        return response.json()