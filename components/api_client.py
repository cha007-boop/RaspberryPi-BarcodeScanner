
import requests


class ApiClient:

    def __init__(self, endpoint_url):
        self.endpoint_url = endpoint_url

    def send_scan(self, barcode, mode):

        scan_request = {
            "barcode": barcode,
            "mode": mode
        }

        try:
            response = requests.post(
                self.endpoint_url,
                json=scan_request,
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
