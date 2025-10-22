Summary 

This repository implements an end-to-end Driverless perception → geometry → planning → control pipeline for an autonomous car navigating a closed cone track.

The robot perceives blue and yellow cones using a YOLOv8-based vision model, determines track boundaries and centerline geometry, and tracks it using a Pure Pursuit controller in Gazebo Harmonic simulation.
System Architecture
+-------------------+
| Gazebo World      |  <-- Simulated blue/yellow cones
+---------+---------+
          |
          v
+-------------------+
| Perception        |  YOLOv8 (Ultralytics)
| cone_detection    |  -> /cones/blue
|                   |  -> /cones/yellow
+---------+---------+
          |
          v
+-------------------+
| Geometry          |  midline_estimator
| Fit boundaries    |  -> /midline (Marker)
+---------+---------+
          |
          v
+-------------------+
| Planning & Control|  path_planner
| Pure Pursuit      |  -> /cmd_vel
+---------+---------+
          |
          v
+-------------------+
| Gazebo Robot      |  driverless_sim
+-------------------+
Workspace Structure
driverless_ws_ros2_yolo/
├── src/
│   ├── cone_detection/      # YOLOv8 detector node
│   ├── midline_estimator/   # Midline generation
│   ├── path_planner/        # Pure Pursuit controller
│   ├── driverless_sim/      # Gazebo world + launch
│   └── eval/                # Evaluation utilities
└── README.md

Perception – Cone Detection (cone_detection)

Model: YOLOv8n (Ultralytics) [1]

Input: /camera/image_raw from Gazebo

Output Topics: /cones/blue, /cones/yellow (geometry_msgs/Point)

Metrics: mAP@0.5, Precision, Recall, FPS


 Geometry - Midline Estimator (midline_estimator)

Creates left/right boundary collections from detection MBS

Fitting smooth splines and computing midpoint MBS

Publishes /midline (visualization_msgs/Marker)

Updates online - no pre-baked path 

Planning - Pure Pursuit Controller (path_planner)

Algorithm: Pure Pursuit [2]

Look-ahead Distance: 1 m

Velocity: 1 m/s constant (can be curvature-aware)

Output Topic: /cmd_vel (geometry_msgs/Twist)

Simulation - Gazebo World (driverless_sim)

Simulator: Gazebo Harmonic + ROS 2 Jazzy

Robot Type: Differential-Drive

World: closed_track.sdf

Launch File: simulation.launch.py

One-command run:

ros2 launch driverless_sim simulation.launch.py use_yolo:=true

Evaluation (eval)

Detection: detection_eval.ipynb – computes mAP and FPS.

Navigation: nav_eval.py – computes mean lateral error & smoothness.

Additional Node: record_path_node.py (optional) – logs /odom → robot_path.csv.


Setup & Build Instructions
Prerequisites

Ubuntu 24.04 with ROS 2 Jazzy Jalisco

Gazebo Harmonic

Python 3.10+

Dependencies:
sudo apt install ros-jazzy-cv-bridge ros-jazzy-gazebo-ros-pkgs
pip install ultralytics opencv-python numpy matplotlib pandas

Build
cd ~/driverless_ws_ros2_yolo
colcon build --symlink-install
source install/setup.bash

Run
ros2 launch driverless_sim simulation.launch.py use_yolo:=true

Topic Graph Example
rqt_graph

Evaluation Procedure
Cone Detection Performance

Run YOLO evaluation:

cd src/eval/eval
python3 detection_eval.py


Navigation Accuracy

Record trajectories:

ros2 run eval record_path_node


Then evaluate:

python3 nav_eval.py

Dataset and Training

Dataset: Public Formula Student Driverless cone dataset (FSOCO [3])

Training: YOLOv8 on custom subset (80/20 split, 640×480 res)

License: CC BY 4.0

References (IEEE Style)

[1] G. Jocher et al., “Ultralytics YOLOv8: Real-Time Object Detection in Python,” Zenodo, 2023. [Online]. Available: https://github.com/ultralytics/ultralytics

[2] R. Coulter, “Implementation of the Pure Pursuit Path Tracking Algorithm,” Carnegie Mellon University, Tech Report CMU-RI-TR-92-01, 1992.

[3] Formula Student Online Cone Dataset (FSOCO), “FSOCO: Formula Student Open Cone Dataset,” 2021. [Online]. Available: https://fsoco-dataset.github.io

[4] Open Robotics, “Gazebo Harmonic Documentation,” 2024. [Online]. Available: https://gazebosim.org/docs/harmonic

[5] Open Robotics, “ROS 2 Jazzy Jalisco Distribution,” ROS Wiki, 2024. [Online]. Available: https://docs.ros.org/en/jazzy