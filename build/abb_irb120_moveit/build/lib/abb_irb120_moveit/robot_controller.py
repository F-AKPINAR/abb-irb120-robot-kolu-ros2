#!/usr/bin/env python3
"""
ABB IRB 120 Robot Controller
ROS 2 Node - Robot'un joint'lerini kontrol et
"""

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from std_msgs.msg import Float64MultiArray
import math
import time

class RobotController(Node):
    def __init__(self):
        super().__init__('abb_robot_controller')

        # Joint publisher (Gazebo'daki controllerlara komut gönder)
        self.joint_pub = self.create_publisher(
            Float64MultiArray,
            '/abb_irb120/joint_command',
            10
        )

        # Joint states subscriber (Robot'un şu anki durumunu al)
        self.joint_sub = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_callback,
            10
        )

        # Timer - 500ms'de bir demo motion
        self.timer = self.create_timer(0.1, self.demo_motion)

        self.get_logger().info('ABB IRB 120 Robot Controller Started ✓')

        # State
        self.motion_phase = 0
        self.start_time = time.time()

    def joint_callback(self, msg):
        """Robot'un şu anki joint açılarını al"""
        # msg.position = [joint1, joint2, joint3, joint4, joint5, joint6]
        self.get_logger().debug(f'Joint positions: {msg.position}')

    def demo_motion(self):
        """
        DEMO MOTION: Basit bir pick & place hareketi

        Senaryo:
        1. Home position → Kolun normal durumu
        2. Reach forward → İleri doğru kolları uzat
        3. Reach down → Aşağı doğru inmek
        4. Grasp → Gripper kapat
        5. Lift → Kaldır
        6. Return home → Geri dön
        """

        elapsed = time.time() - self.start_time

        # Hareket sırası (her faz 2 saniye)
        phase = int(elapsed / 2) % 6

        # Joint command oluştur [j1, j2, j3, j4, j5, j6]
        cmd = Float64MultiArray()

        if phase == 0:  # HOME POSITION
            self.get_logger().info("Motion: HOME POSITION")
            cmd.data = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

        elif phase == 1:  # REACH FORWARD (Kolları uzat)
            self.get_logger().info("Motion: REACH FORWARD")
            cmd.data = [0.0, -0.5, 0.5, 0.0, 0.0, 0.0]

        elif phase == 2:  # REACH DOWN (Aşağı in)
            self.get_logger().info("Motion: REACH DOWN")
            cmd.data = [0.0, -1.0, 1.0, 0.0, -0.5, 0.0]

        elif phase == 3:  # GRASP (Gripper kapat)
            self.get_logger().info("Motion: GRASP (Simulated)")
            cmd.data = [0.0, -1.0, 1.0, 0.0, -0.5, 0.0]

        elif phase == 4:  # LIFT (Kaldır)
            self.get_logger().info("Motion: LIFT")
            cmd.data = [0.0, -0.5, 0.5, 0.0, -0.3, 0.0]

        elif phase == 5:  # RETURN HOME (Ev'e dön)
            self.get_logger().info("Motion: RETURN HOME")
            cmd.data = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

        # Komut gönder
        self.joint_pub.publish(cmd)

def main(args=None):
    rclpy.init(args=args)

    controller = RobotController()

    try:
        rclpy.spin(controller)
    except KeyboardInterrupt:
        pass
    finally:
        controller.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
