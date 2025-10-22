from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    use_yolo = LaunchConfiguration('use_yolo', default='true')

    return LaunchDescription([
        DeclareLaunchArgument('use_yolo', default_value='true'),

        # Launch Gazebo server + GUI
        Node(
            package='gazebo_ros',
            executable='gzserver',
            arguments=['-r', 'src/driverless_sim/worlds/closed_track.sdf'],
            output='screen'
        ),
        Node(
            package='gazebo_ros',
            executable='gzclient',
            output='screen'
        ),

        # Launch perception, midline, and planner
        Node(
            package='cone_detection',
            executable='detect_node',
            output='screen',
            condition=use_yolo
        ),
        Node(
            package='midline_estimator',
            executable='midline_node',
            output='screen'
        ),
        Node(
            package='path_planner',
            executable='pure_pursuit_node',
            output='screen'
        ),
    ])
