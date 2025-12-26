import cv2
import numpy as np

class DriftDetector:
    def __init__(self, frame_width):
        self.center_x = frame_width // 2

    def get_error(self, frame):
        """
        Positive error → robot drifted right
        Negative error → robot drifted left
        """

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Red color mask (two ranges in HSV)
        lower_red1 = np.array([0, 120, 70])
        upper_red1 = np.array([10, 255, 255])
        lower_red2 = np.array([170, 120, 70])
        upper_red2 = np.array([180, 255, 255])

        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        mask = mask1 | mask2

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if not contours:
            return 0.0  # no detection → assume no drift

        largest = max(contours, key=cv2.contourArea)

        M = cv2.moments(largest)
        if M["m00"] == 0:
            return 0.0

        cx = int(M["m10"] / M["m00"])

        # Normalize error
        error = (cx - self.center_x) / self.center_x
        return error

if __name__ == "__main__":
    from src.virtual_robot import VirtualRobot
    from src.virtual_camera import VirtualCamera
    import time

    robot = VirtualRobot()
    camera = VirtualCamera()
    detector = DriftDetector(frame_width=640)

    for _ in range(30):
        robot.update(0.5, 0.6, 0.1)
        frame = camera.capture(robot.get_state())

        error = detector.get_error(frame)
        print("Drift error:", round(error, 3))

        cv2.imshow("Camera", frame)
        cv2.waitKey(100)

    cv2.destroyAllWindows()
