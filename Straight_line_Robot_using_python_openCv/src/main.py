import time
import cv2

from src.virtual_robot import VirtualRobot
from src.virtual_motor import VirtualMotorDriver
from src.virtual_camera import VirtualCamera
from src.drift_detector import DriftDetector
from src.pid_controller import PIDController


def main():
    robot = VirtualRobot()
    motor = VirtualMotorDriver()
    camera = VirtualCamera()
    detector = DriftDetector(frame_width=640)
    pid = PIDController()

    base_speed = 0.6   # forward speed
    dt = 0.1          # time step

    for _ in range(200):
        # Read motor speeds
        left, right = motor.get_speed()

        # Update robot motion
        robot.update(left, right, dt)

        # Camera capture
        frame = camera.capture(robot.get_state())

        # Drift detection
        error = detector.get_error(frame)

        # PID correction
        correction = pid.compute(error)

        # Motor control
        left_speed = base_speed - correction
        right_speed = base_speed + correction

        motor.set_speed(left_speed, right_speed)

        # Debug info
        cv2.putText(frame, f"Error: {error:.3f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f"L: {left_speed:.2f} R: {right_speed:.2f}", (10, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.imshow("Straight Line Control", frame)
        cv2.waitKey(50)

        time.sleep(dt)

    motor.stop()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
