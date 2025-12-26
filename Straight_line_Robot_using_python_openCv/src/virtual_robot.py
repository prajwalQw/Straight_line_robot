import math

class VirtualRobot:
    def __init__(self):
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        self.wheel_base = 0.2
        self.max_speed = 1.0

    def update(self, left_speed, right_speed, dt):
        v_l = left_speed * self.max_speed
        v_r = right_speed * self.max_speed

        v = (v_l + v_r) / 2.0
        omega = (v_r - v_l) / self.wheel_base

        self.theta += omega * dt
        self.x += v * math.cos(self.theta) * dt
        self.y += v * math.sin(self.theta) * dt

    def get_state(self):
        return {"x": self.x, "y": self.y, "theta": self.theta}
