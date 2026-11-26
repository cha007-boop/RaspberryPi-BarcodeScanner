
from sense_hat import SenseHat


class SenseHatController:

    def __init__(self):
        self.sense = SenseHat()
        self.mode = "Add"

        self.update_display()

    def update_display(self):
        if self.mode == "Add":
            self.sense.show_letter(
                "A",
                text_colour=[0, 255, 0],
                back_colour=[0, 0, 0]
            )
        else:
            self.sense.show_letter(
                "S",
                text_colour=[255, 0, 0],
                back_colour=[0, 0, 0]
            )

    def handle_events(self):
        for event in self.sense.stick.get_events():

            if event.action != "pressed":
                continue

            if event.direction == "up":
                self.set_mode("Add")

            elif event.direction == "down":
                self.set_mode("Subtract")

    def set_mode(self, mode):
        if mode not in ("Add", "Subtract"):
            raise ValueError("Invalid mode")

        self.mode = mode
        self.update_display()

        print(f"Mode changed to: {self.mode}")

    def get_mode(self):
        return self.mode
