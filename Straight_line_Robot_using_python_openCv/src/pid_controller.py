from simple_pid import PID

class PIDController:
    def __init__(self):
        self.pid = PID(
            Kp=0.8,
            Ki=0.0,
            Kd=0.1,
            setpoint=0.0
        )
        self.pid.output_limits = (-0.3, 0.3)

    def compute(self, error):
        return self.pid(error)
