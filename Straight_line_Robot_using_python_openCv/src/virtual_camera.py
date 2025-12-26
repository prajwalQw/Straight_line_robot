import numpy as np
import cv2
import random

class VirtualCamera:
    def __init__(self, width=640, height=480):
        self.width = width
        self.height = height

        # Reference center line (ideal straight motion)
        self.center_x = width // 2

        # Conversion: meters → pixels
        self.meter_to_pixel = 100  

    def capture(self, robot_state):
        """
        Generates a camera image based on robot's lateral position.
        """
        # Blank image
        frame = np.zeros((self.height, self.width, 3), dtype=np.uint8)

        # Ideal center line
        cv2.line(
            frame,
            (self.center_x, 0),
            (self.center_x, self.height),
            (0, 255, 0),
            1
        )

        # Robot projected position (with noise)
        drift_pixels = int(robot_state['y'] * self.meter_to_pixel)
        noise = random.randint(-2, 2)

        robot_x = self.center_x + drift_pixels + noise

        # Draw robot position
        cv2.circle(
            frame,
            (robot_x, self.height // 2),
            6,
            (0, 0, 255),
            -1
        )

        return frame

if __name__ == "__main__":
    import time
    from src.virtual_robot import VirtualRobot

    robot = VirtualRobot()
    camera = VirtualCamera()

    for _ in range(30):
        robot.update(0.5, 0.6, 0.1)
        frame = camera.capture(robot.get_state())

        cv2.imshow("Virtual Camera", frame)
        cv2.waitKey(100)

    cv2.destroyAllWindows()
