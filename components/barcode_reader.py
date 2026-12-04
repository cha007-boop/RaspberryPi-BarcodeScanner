
from evdev import InputDevice, categorize, ecodes, list_devices


class BarcodeReader:

    def __init__(self, on_scan, device_path=None):
        if device_path is None:
            device_path = self._select_device_path()

        self.device = InputDevice(device_path)
        self.on_scan = on_scan
        self.barcode = ""

    @staticmethod
    def _select_device_path():
        devices = []
        for path in list_devices():
            device = InputDevice(path)
            try:
                devices.append((path, device.name))
            finally:
                device.close()

        if not devices:
            raise RuntimeError("No input devices found under /dev/input.")

        for path, name in devices:
            if "scanner" in name.lower():
                print(f"Barcode scanner selected: {path} - {name}")
                return path

        print("Available input devices:")
        for number, (path, name) in enumerate(devices, start=1):
            print(f"{number}. {path} - {name}")

        while True:
            selection = input("Select the barcode scanner by list number: ")
            try:
                index = int(selection) - 1
            except ValueError:
                print("Please enter a number from the list.")
                continue

            if 0 <= index < len(devices):
                return devices[index][0]

            print(f"Please enter a number between 1 and {len(devices)}.")

    def start(self):
        print(f"Barcode reader connected: {self.device.name}")

        for event in self.device.read_loop():

            if event.type != ecodes.EV_KEY:
                continue

            key = categorize(event)

            if key.keystate != key.key_down:
                continue

            keycode = key.keycode

            # Barcode is complete
            if keycode == "KEY_ENTER":
                if self.barcode:
                    self.on_scan(self.barcode)
                    self.barcode = ""

                continue

            # Convert key events to characters
            if isinstance(keycode, list):
                keycode = keycode[0]

            if keycode.startswith("KEY_"):
                char = keycode[4:]

                if len(char) == 1 and char.isalnum():
                    self.barcode += char.lower()
