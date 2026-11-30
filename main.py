
from getpass import getpass
import threading
from queue import Queue, Empty

from components import (
    BarcodeReader,
    SenseHatController,
    ApiClient
)

# Configuration
API_ENDPOINT = "https://smartkitchenapi20261123093015-g3hmc6hgasf9esh2.italynorth-01.azurewebsites.net/api/groceries/scan/"
API_AUTHENDPOINT = "https://smartkitchenapi20261123093015-g3hmc6hgasf9esh2.italynorth-01.azurewebsites.net/api/auth/"

def main():
    username = input("Username: ")
    password = getpass("Password: ")
    api_client = ApiClient(API_ENDPOINT, API_AUTHENDPOINT)

    try:
        api_client.authenticate(username, password)
    except RuntimeError as error:
        print(error)
        return

    # Queue for communication between components
    barcode_queue = Queue()

    # Initialize components
    sense_controller = SenseHatController()

    barcode_reader = BarcodeReader(
        on_scan=barcode_queue.put
    )

    # Run barcode reader in a separate thread
    scanner_thread = threading.Thread(
        target=barcode_reader.start,
        daemon=True
    )

    scanner_thread.start()

    print("Application started!")
    print(f"Current mode: {sense_controller.get_mode()}")

    try:
        while True:

            # Handle joystick input
            sense_controller.handle_events()

            # Check whether a barcode has been scanned
            try:
                barcode = barcode_queue.get(timeout=0.05)

                mode = sense_controller.get_mode()

                print(f"\nBarcode: {barcode}")
                print(f"Mode: {mode}")

                # Send barcode and mode to backend
                api_client.send_scan(barcode, mode)

            except Empty:
                pass

    except KeyboardInterrupt:
        print("\nShutting down...")

    finally:
        sense_controller.sense.clear()


if __name__ == "__main__":
    main()
