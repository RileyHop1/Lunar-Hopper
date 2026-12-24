from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            Node(
                package="depthai_ros_driver_v3",
                executable="driver",
                namespace="oak",
                output="screen",
                parameters=[
                    {
                        "stereo.i_publish_synced_rect_pair": True,
                        "pipeline_gen.i_enable_imu": True,
                        "pipeline_gen.i_pipeline_type": "depth",
                    }
                ],
            )
        ]
    )
