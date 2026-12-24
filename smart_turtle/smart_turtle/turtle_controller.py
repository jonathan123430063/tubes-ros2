import math
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String
from turtlesim.msg import Pose

LEBAR_ARENA = 11.0889
MARGIN_AMAN = 1.0
DURASI_BELOK = 0.3
MODE_KECEPATAN = {
    'lambat': (0.8, 0.8),
    'normal': (1.5, 1.5),
    'cepat': (2.5, 2.0),
}


class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.create_subscription(String, 'keyboard_command', self.terima_perintah, 10)
        self.create_subscription(Pose, 'turtle1/pose', self.terima_pose, 10)
        self.pub_cmd = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.create_timer(0.1, self.kirim_perintah)
        self.mode = 'normal'
        self.arah_maju = 0.0
        self.arah_belok = 0.0
        self.belok_sampai = 0.0
        self.pose = None

    def terima_pose(self, pesan):
        self.pose = pesan

    def terima_perintah(self, pesan):
        perintah = pesan.data
        self.get_logger().info(f'Perintah diterima: {perintah}')
        if perintah == 'maju':
            self.arah_maju = 1.0
        elif perintah == 'mundur':
            self.arah_maju = -1.0
        elif perintah == 'berhenti':
            self.arah_maju = 0.0
        elif perintah in ('kiri', 'kanan'):
            self.arah_belok = 1.0 if perintah == 'kiri' else -1.0
            self.belok_sampai = time.monotonic() + DURASI_BELOK
        elif perintah in MODE_KECEPATAN:
            self.mode = perintah
            self.get_logger().info(f'Mode kecepatan: {perintah}')

    def terlalu_dekat_dinding(self):
        if self.pose is None or self.arah_maju == 0.0:
            return False
        gerak_x = self.arah_maju * math.cos(self.pose.theta)
        gerak_y = self.arah_maju * math.sin(self.pose.theta)
        x, y = self.pose.x, self.pose.y
        if x < MARGIN_AMAN and gerak_x < 0:
            return True
        if x > LEBAR_ARENA - MARGIN_AMAN and gerak_x > 0:
            return True
        if y < MARGIN_AMAN and gerak_y < 0:
            return True
        if y > LEBAR_ARENA - MARGIN_AMAN and gerak_y > 0:
            return True
        return False

    def kirim_perintah(self):
        kecepatan, putaran = MODE_KECEPATAN[self.mode]
        if self.terlalu_dekat_dinding():
            self.arah_maju = 0.0
            self.get_logger().warn('Dekat dinding, kura-kura berhenti otomatis')
        pesan = Twist()
        pesan.linear.x = self.arah_maju * kecepatan
        if time.monotonic() < self.belok_sampai:
            pesan.angular.z = self.arah_belok * putaran
        self.pub_cmd.publish(pesan)


def main(args=None):
    rclpy.init(args=args)
    node = TurtleController()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
