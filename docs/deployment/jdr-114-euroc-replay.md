# JDR-114: EuRoC stereo-inertial workstation replay

**Run date:** December 17, 2026  
**Scope:** Offline bench replay in the Lunar Hopper ROS 2 Jazzy development container, on a workstation. No sensors or target Jetson were used.  
**Result:** Stereo/IMU playback and live pose output verified. Trajectory export, point-cloud output, and accuracy are still open.

## Fixture and setup

- [EuRoC V1_02 Medium ROS 2 fixture](https://github.com/introlab/rtabmap_ros/releases/tag/0.23.13), archive `euroc_V1_02_medium_bag.zip` (published ZIP checksum: `72e4f979d1e9ba814ad1bf97409cc9d9e1da6bacad4529eb42376d598af66aee`, not independently checked in this run). Keep the recording outside Git.
- The input topics were `/cam0/image_raw` and `/cam1/image_raw` (`sensor_msgs/msg/Image`), plus `/imu0` (`sensor_msgs/msg/Imu`). One image header on each stream and an IMU message with angular velocity and linear acceleration were read during playback.
- An initial OpenVINS build stopped after the C++ compiler was killed; the cause was not measured. The single-job retry exposed legacy ROS header names. The build using the unmerged [OpenVINS Jazzy compatibility PR #500](https://github.com/rpng/open_vins/pull/500) succeeded in a separate workspace inside the existing Jazzy container. The exact tested checkout SHA was not captured in the run notes. Record it on rerun; do not treat the PR as a released dependency. Its separate Dockerfile was not part of this procedure.

## Repeat the replay

Use the same running container for all terminals. Source Jazzy in each shell and source the successful OpenVINS workspace in the estimator shell. Make the extracted bag directory visible to the container, with the SQLite data and metadata together. Replace the example paths with the actual workspace and bag locations.

**Estimator shell**, before starting playback:

```bash
source /opt/ros/jazzy/setup.bash
source <openvins-workspace>/install/setup.bash
ros2 launch ov_msckf subscribe.launch.py config:=euroc_mav use_stereo:=true max_cameras:=2 rviz_enable:=false
```

**Playback shell**, one pass at the default 1× speed:

```bash
source /opt/ros/jazzy/setup.bash
ros2 bag info <bag-directory>
ros2 bag play <bag-directory>
```

The original run reported a missing `asctec_hl_comm` message type for `/fcu/motor_speed`. This topic is not an estimator input. For a rerun, optionally restrict playback to the three input topics with `--topics /cam0/image_raw /cam1/image_raw /imu0`.

**Observation shell**, while playback is running:

```bash
source /opt/ros/jazzy/setup.bash
ros2 topic echo /ov_msckf/poseimu --field pose.pose.position
```

## Observed results and limits

- The bag opened read-only. OpenVINS published changing position estimates on `/ov_msckf/poseimu`. One sample was approximately `(0.0376, -0.1341, -0.0037) m` in the estimator's reference frame.
- The estimator log showed `dist = 74.59 m`, the estimated distance accumulated along the path, not displacement from the origin or a ground-truth measurement. Two sampled updates took 5.4–5.7 ms; this is not a sustained throughput benchmark.
- No trajectory file or point cloud was saved or inspected. No comparison to ground truth was performed. The workstation run is not evidence of Jetson compatibility or a dense terrain map.
- Next: once target storage is available, use the same fixture for the Jetson replay, capture the trajectory and inspect any 3D output. Keep the team's own capture-to-map delivery separate.

Sources: [JDR-114](https://uwjdr.atlassian.net/browse/JDR-114) · [OpenVINS launch](https://github.com/rpng/open_vins/blob/master/ov_msckf/launch/subscribe.launch.py) · [OpenVINS timing and distance log](https://github.com/rpng/open_vins/blob/master/ov_msckf/src/core/VioManager.cpp)
