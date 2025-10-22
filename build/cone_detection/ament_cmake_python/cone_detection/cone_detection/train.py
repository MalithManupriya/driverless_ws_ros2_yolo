from ultralytics import YOLO
model = YOLO('yolov8n.pt')
model.train(data='data/cones.yaml', epochs=50, imgsz=640, batch=16, name='cone_detector')
