import time

class AutomaticDoor:
    def __init__(self, auto_close_time=5):
        self.state = "CLOSED"
        self.auto_close_time = auto_close_time
        self.last_motion_time = None

    def open_door(self):
        if self.state in ["OPEN", "OPENING"]:
            print("Door already open or opening.")
            return
        
        print("Opening door...")
        self.state = "OPENING"
        time.sleep(2)

        self.state = "OPEN"
        self.last_motion_time = time.time()
        print("Door is OPEN")

    def close_door(self):
        if self.state in ["CLOSED", "CLOSING"]:
            print("Door already closed or closing.")
            return
        
        print("Closing door...")
        self.state = "CLOSING"
        time.sleep(2)

        self.state = "CLOSED"
        print("Door is CLOSED")

    def detect_motion(self):
        print("Motion detected!")
        self.open_door()
        self.last_motion_time = time.time()

    def check_auto_close(self):
        if self.state == "OPEN" and self.last_motion_time:
            if time.time() - self.last_motion_time >= self.auto_close_time:
                self.close_door()

    def status(self):
        print(f"Door state: {self.state}")


def run_system():
    door = AutomaticDoor(auto_close_time=5)

    print("=== Automatic Door System ===")
    print("Commands: approach | wait | status | exit\n")

    while True:
        try:
            action = input("Input: ").lower()
        except EOFError:
            break

        if action == "exit":
            print("System shutting down...")
            break

        elif action == "approach":
            door.detect_motion()

        elif action == "wait":
            print("Waiting...")
            time.sleep(1)
            door.check_auto_close()

        elif action == "status":
            door.status()

        else:
            print("Invalid command.")

        # Always check auto-close after each action
        door.check_auto_close()


run_system()