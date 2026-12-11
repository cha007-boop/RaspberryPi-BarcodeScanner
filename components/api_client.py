
import requests


class ApiClient:

    def __init__(self, endpoint_url, auth_endpoint_url):
        self.endpoint_url = endpoint_url
        self.auth_endpoint_url = auth_endpoint_url
        self.token = None

    def authenticate(self, username, password):
        try:
            response = requests.post(
                self.auth_endpoint_url + "login/",
                json={
                    "username": username,
                    "password": password
                },
                timeout=30
            )
            response.raise_for_status()
            auth_response = response.json()
        except (requests.RequestException, ValueError) as error:
            raise RuntimeError(f"Authentication request failed: {error}") from error

        if not isinstance(auth_response, dict):
            raise RuntimeError("Authentication response must be a JSON object.")

        token = auth_response.get("token")
        if not isinstance(token, str) or not token.strip():
            raise RuntimeError("Authentication response did not contain a valid token.")

        self.token = token

    def send_scan(self, barcode, mode):
        if self.token is None:
            raise RuntimeError("Authenticate before sending scans.")

        scan_request = {
            "barcode": barcode,
            "mode": mode
        }

        try:
            response = requests.post(
                self.endpoint_url,
                json=scan_request,
                headers={"Authorization": f"Bearer {self.token}"},
                timeout=5
            )

            response.raise_for_status()

            print(f"Scan successfully sent: {barcode}")
            return response

        except requests.RequestException as error:
            print(
                f"Failed to send scan for barcode {barcode} "
                f"in mode {mode} ({type(error).__name__}): {error}"
            )

            if error.response is not None:
                print(
                    f"Server response: HTTP {error.response.status_code} "
                    f"{error.response.reason}"
                )
                if error.response.text:
                    print(f"Response body: {error.response.text}")

            return None
