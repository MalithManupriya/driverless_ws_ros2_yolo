import rclpy, numpy as np
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
from visualization_msgs.msg import Marker

class PurePursuit(Node):
    def __init__(self):
        super().__init__('pure_pursuit')
        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub_path = self.create_subscription(Marker, '/midline', self.path_cb, 10)
        self.sub_pose = self.create_subscription(PoseStamped, '/robot_pose', self.pose_cb, 10)
        self.lookahead = 1.0
        self.path = []; self.pose = None

    def path_cb(self, msg):
        self.path = [(p.x, p.y) for p in msg.points]

    def pose_cb(self, msg):
        self.pose = np.array([msg.pose.position.x, msg.pose.position.y])
        self.control()

    def control(self):
        if not self.path or self.pose is None: return
        path = np.array(self.path)
        dists = np.linalg.norm(path - self.pose, axis=1)
        goal_idx = np.argmin(np.abs(dists - self.lookahead))
        goal = path[goal_idx]
        dx, dy = goal - self.pose
        angle = np.arctan2(dy, dx)
        cmd = Twist()
        cmd.linear.x = 1.0
        cmd.angular.z = 2.0 * angle
        self.cmd_pub.publish(cmd)

def main():
    rclpy.init(); rclpy.spin(PurePursuit()); rclpy.shutdown()
