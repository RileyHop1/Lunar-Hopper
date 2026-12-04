FROM ros:jazzy-ros-base-noble

SHELL ["/bin/bash", "-c"]
WORKDIR /ros_ws

COPY packages/lunar_hopper_environment_test/ src/lunar_hopper_environment_test/
# Add this role's ROS package once it exists, for example:
# COPY packages/lunar_hopper_module_topics/ src/lunar_hopper_module_topics/

RUN source /opt/ros/jazzy/setup.bash \
    && apt-get update \
    && rosdep update \
    && rosdep install --from-paths src --ignore-src -y \
    && rm -rf /var/lib/apt/lists/* \
    && colcon build

ENV ROS_DOMAIN_ID=6

# Stand-in entry point: check the workspace and exit. No runtime service yet.
CMD ["bash", "-c", "source /ros_ws/install/setup.bash && echo 'Module image' && ros2 pkg prefix lunar_hopper_environment_test"]
