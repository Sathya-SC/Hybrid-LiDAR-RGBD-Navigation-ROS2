from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package="depthimage_to_laserscan",
            executable="depthimage_to_laserscan_node",
            name="depth_to_scan",
            output="screen",
            remappings=[
                ("depth", "/camera/depth/image_raw"),
                ("depth_camera_info", "/camera/depth/camera_info"),
                ("scan", "/scan_rgbd"),
            ],
            parameters=[{
                "output_frame_id": "camera_link_optical",
                "range_min": 0.2,
                "range_max": 5.0,
                "scan_time": 0.1,
                "scan_height": 10,
                "use_sim_time": True
            }],
        ),
    ])
