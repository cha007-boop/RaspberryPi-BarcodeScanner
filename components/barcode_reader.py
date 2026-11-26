
from evdev import InputDevice, categorize, ecodes


class BarcodeReader:

    def __init__(self, on_scan, device_path="/dev/input/event3"):
        self.device = InputDevice(device_path)
        self.on_scan = on_scan
        self.barcode = ""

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
