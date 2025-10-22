import rclpy, numpy as np
from rclpy.node import Node
from geometry_msgs.msg import Point
from visualization_msgs.msg import Marker
from std_msgs.msg import Header, ColorRGBA

class MidlineEstimator(Node):
    def __init__(self):
        super().__init__('midline_estimator')
        self.blue, self.yellow = [], []
        self.sub_b = self.create_subscription(Point, '/cones/blue', self.blue_cb, 10)
        self.sub_y = self.create_subscription(Point, '/cones/yellow', self.yellow_cb, 10)
        self.pub = self.create_publisher(Marker, '/midline', 10)

    def blue_cb(self, msg): self.blue.append((msg.x, msg.y)); self.update()
    def yellow_cb(self, msg): self.yellow.append((msg.x, msg.y)); self.update()

    def update(self):
        if len(self.blue) < 3 or len(self.yellow) < 3: return
        n = min(len(self.blue), len(self.yellow))
        mids = (np.array(self.blue[:n]) + np.array(self.yellow[:n])) / 2
        m = Marker()
        m.header = Header(frame_id='map')
        m.type = Marker.LINE_STRIP
        m.scale.x = 0.05
        m.color = ColorRGBA(r=0.0, g=1.0, b=0.0, a=1.0)
        for x, y in mids:
            p = Point(x=float(x), y=float(y), z=0.0)
            m.points.append(p)
        self.pub.publish(m)

def main():
    rclpy.init(); rclpy.spin(MidlineEstimator()); rclpy.shutdown()
