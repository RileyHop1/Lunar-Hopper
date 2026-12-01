# Software roadmap

This working plan supports the [Lunar Hopper transition](https://uwjdr.atlassian.net/browse/JDR-51). See the [project overview](README.md) for the mission and demonstrator scope.

## 1. Carry forward the development foundation

The ROS 2 Jazzy workspace, ARM64 container build, and GitHub Actions checks provide the starting point. The existing tests check C++ and Python node startup and C++ to Python messaging. The [environment guide](environment/README.md) explains how to run them.

- Update the project documentation and the repository and test identifiers in [JDR-49](https://uwjdr.atlassian.net/browse/JDR-49) and [JDR-54](https://uwjdr.atlassian.net/browse/JDR-54).
- Extend the current C++ and Python CI checks in [JDR-53](https://uwjdr.atlassian.net/browse/JDR-53).
- Create the basic ROS 2 package in [JDR-55](https://uwjdr.atlassian.net/browse/JDR-55). The package milestone is a clean build and discovery by ROS 2.

## 2. Select the survey drone and stationary mapping hub

- Revisit [JDR-58](https://uwjdr.atlassian.net/browse/JDR-58) and [JDR-59](https://uwjdr.atlassian.net/browse/JDR-59) for a lightweight drone, camera, communications module, sensors, battery and compatible STM32 flight controller. Treat approximately $150 as a target pending a complete bill of materials and flight tests.
- Use existing autopilot firmware for onboard sensor fusion, stabilization, waypoint navigation and failsafes. PX4 is preferred for ROS 2 integration; confirm supported hardware, firmware and interfaces before committing to it.
- Verify the Jetson runtime and ROS 2 Jazzy/ARM64 deployment assumptions in [JDR-52](https://uwjdr.atlassian.net/browse/JDR-52) and [JDR-47](https://uwjdr.atlassian.net/browse/JDR-47). Original Nano software compatibility and mapping throughput remain open risks.

## 3. Build the distributed mapping pipeline

- Define camera calibration, acquisition timestamps, clock alignment, vehicle identifiers, coordinate frames and telemetry interfaces. Keep image transport separate from flight-critical control.
- Establish bench tests for image and telemetry reception, recording, packet loss and delayed data. Compare live streaming against recorded replay.
- Evaluate visual or visual-inertial SLAM on the hub using recorded surveys. Determine whether raw synchronized IMU samples are needed in addition to fused flight estimates.
- Add dense reconstruction or depth processing and elevation-grid export; sparse SLAM landmarks alone do not constitute a topographic map. Benchmark map quality, latency, memory and throughput.

## 4. Validate the single-drone demonstration

Progress from bench replay to supervised manual flight, then preplanned route execution with local autopilot failsafes. Demonstrate overlapping image collection, mapping at the stationary hub, and comparison against known terrain features or elevation measurements. Agree on quantitative acceptance thresholds before integrated testing. Validate safe behavior on communications loss independently of SLAM availability.

## 5. Prepare for future multi-drone mapping

Keep per-vehicle streams, calibration, timestamps and local frames separate; plan inter-vehicle map alignment and shared-map integration. Multi-drone flight, route allocation and concurrent mapping are future extensions requiring separate validation, not commitments for the current capstone demonstration.

The [previous SAR roadmap](https://github.com/RileyHop1/Lunar-Hopper/blob/665cfd7ad11caf90c4cba1583f458345bb0709cf/docs/software-roadmap.md) preserves the original development plan and diagram.
