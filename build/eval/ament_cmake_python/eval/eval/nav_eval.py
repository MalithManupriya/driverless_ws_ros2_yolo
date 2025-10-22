"""
Navigation Evaluation Script
Compute lateral error and smoothness metrics.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def compute_lateral_error(gt_centerline, robot_path):
    """Compute mean and standard deviation of lateral deviation."""
    n = min(len(gt_centerline), len(robot_path))
    diffs = gt_centerline[:n] - robot_path[:n]
    errors = np.linalg.norm(diffs, axis=1)
    return np.mean(errors), np.std(errors)

def compute_path_smoothness(path):
    """Compute average curvature change (smaller is smoother)."""
    diffs = np.diff(path, axis=0)
    headings = np.arctan2(diffs[:,1], diffs[:,0])
    d_heading = np.diff(headings)
    return np.mean(np.abs(d_heading))

if __name__ == "__main__":
    # Load CSVs of recorded trajectories (x,y)
    gt_centerline = np.loadtxt("centerline.csv", delimiter=",")
    robot_path = np.loadtxt("robot_path.csv", delimiter=",")

    mean_err, std_err = compute_lateral_error(gt_centerline, robot_path)
    smoothness = compute_path_smoothness(robot_path)

    print(f"Mean Lateral Error: {mean_err:.3f} m")
    print(f"Std Lateral Error: {std_err:.3f} m")
    print(f"Path Smoothness (Δcurvature): {smoothness:.3f}")

    # Plot comparison
    plt.figure()
    plt.plot(gt_centerline[:,0], gt_centerline[:,1], 'g--', label='Ground Truth Centerline')
    plt.plot(robot_path[:,0], robot_path[:,1], 'b-', label='Robot Path')
    plt.legend()
    plt.title('Path Tracking Evaluation')
    plt.xlabel('X [m]')
    plt.ylabel('Y [m]')
    plt.axis('equal')
    plt.show()
