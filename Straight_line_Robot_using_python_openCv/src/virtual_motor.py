class VirtualMotorDriver:
    def __init__(self):
        self.left_speed = 0.0
        self.right_speed = 0.0

    def set_speed(self, left, right):
        """
        left, right: values between 0 and 1
        """
        self.left_speed = max(0.0, min(1.0, left))
        self.right_speed = max(0.0, min(1.0, right))

    def get_speed(self):
        return self.left_speed, self.right_speed

    def stop(self):
        self.left_speed = 0.0
        self.right_speed = 0.0

if __name__ == "__main__":
    motor = VirtualMotorDriver()
    motor.set_speed(0.6, 0.4)
    print(motor.get_speed())
