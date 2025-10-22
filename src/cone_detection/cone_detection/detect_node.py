import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import Point
from cv_bridge import CvBridge
from ultralytics import YOLO
import cv2, numpy as np

class ConeDetector(Node):
    def __init__(self):
        super().__init__('cone_detector')
        self.bridge = CvBridge()
        self.model = YOLO("yolov8n.pt")  # auto-downloads
        self.sub = self.create_subscription(Image, '/camera/image_raw', self.callback, 10)
        self.pub_blue = self.create_publisher(Point, '/cones/blue', 10)
        self.pub_yellow = self.create_publisher(Point, '/cones/yellow', 10)
        self.get_logger().info("YOLOv8 cone detector ready.")

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        results = self.model(frame)
        for box in results[0].boxes.xyxy:
            x1, y1, x2, y2 = map(int, box)
            roi = frame[y1:y2, x1:x2]
            if roi.size == 0: continue
            avg = np.mean(roi, axis=(0,1))  # BGR average
            p = Point(); p.x, p.y = float((x1+x2)/2), float((y1+y2)/2)
            if avg[0] > avg[2]: self.pub_blue.publish(p)
            else: self.pub_yellow.publish(p)

def main():
    rclpy.init(); node = ConeDetector(); rclpy.spin(node); rclpy.shutdown()

if __name__ == '__main__':
    main()
