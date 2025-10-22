# Driverless Subsystem – YOLOv8 + Gazebo Harmonic (ROS 2 Jazzy)

## Build & Run
```bash
cd ~/driverless_ws_ros2_yolo
colcon build
source install/setup.bash
ros2 launch driverless_sim simulation.launch.py use_yolo:=true
