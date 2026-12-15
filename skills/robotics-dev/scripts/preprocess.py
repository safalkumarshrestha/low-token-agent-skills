import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'robotics-dev'
SUMMARY = 'Develop ROS2 nodes, kinematics, and sensor fusion.'
EXTENSIONS = ['.py', '.cpp', '.xml', '.yaml']
SIGNALS = ['rclpy|rclcpp|topic|service|tf2|odom|imu|lidar|qos|urdf', 'sleep\\(']
CHECKS = ['Verify QoS compatibility & coordinate frame transforms (tf2)', 'Watch control loop timing & watchdog safety stops']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
