# Shared ROS 2 Jazzy bench image. The filename and registry name are legacy identifiers.
FROM ros:jazzy-ros-base-noble


SHELL ["/bin/bash", "-c"]
WORKDIR /ros_ws


COPY packages/ src/

RUN source /opt/ros/jazzy/setup.bash \
    && apt-get update \
    && rosdep update \
    && rosdep install --from-paths src --ignore-src -y \
    && rm -rf /var/lib/apt/lists/*

RUN source /opt/ros/jazzy/setup.bash \
    && colcon build

ENV ROS_DOMAIN_ID=6

CMD ["bash"]