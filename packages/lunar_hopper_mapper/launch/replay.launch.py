from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    parameters = [
        {
            "frame_id": LaunchConfiguration("frame_id"),
            "subscribe_rgbd": False,
            "subscribe_odom_info": True,
            "wait_imu_to_init": True,
            "subscribe_stereo": True,
            "approx_sync": True,
            "use_sim_time": True,
        }
    ]
    remappings = [
        ("right/image_rect", "/oak/right/image_rect"),
        ("left/image_rect", "/oak/left/image_rect"),
        ("right/camera_info", "/oak/right/camera_info"),
        ("left/camera_info", "/oak/left/camera_info"),
        ("imu", "/oak/imu/data"),
    ]

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "database_path", default_value="/tmp/rtabmap.db"
            ),
            DeclareLaunchArgument(
                "frame_id", default_value="oak-d-base-frame"
            ),
            Node(
                package="rtabmap_odom",
                executable="stereo_odometry",
                output="screen",
                parameters=parameters,
                remappings=remappings,
            ),
            Node(
                package="rtabmap_slam",
                executable="rtabmap",
                output="screen",
                parameters=[
                    *parameters,
                    {"database_path": LaunchConfiguration("database_path")},
                ],
                remappings=remappings,
                arguments=["-d"],
            ),
        ]
    )
