# Software roadmap

This working plan supports the [Lunar Hopper transition](https://uwjdr.atlassian.net/browse/JDR-51). See the [project overview](README.md) for the mission and demonstrator scope.

## 1. Carry forward the development foundation

The ROS 2 Jazzy workspace, ARM64 container build, and GitHub Actions checks provide the starting point. The existing tests check C++ and Python node startup and C++ to Python messaging. The [environment guide](environment/README.md) explains how to run them.

- Update the project documentation and the repository and test identifiers in [JDR-49](https://uwjdr.atlassian.net/browse/JDR-49) and [JDR-54](https://uwjdr.atlassian.net/browse/JDR-54).
- Extend the current C++ and Python CI checks in [JDR-53](https://uwjdr.atlassian.net/browse/JDR-53).
- Create the basic ROS 2 package in [JDR-55](https://uwjdr.atlassian.net/browse/JDR-55). The package milestone is a clean build and discovery by ROS 2.

## 2. Prove recorded replay first

- Choose a representative recording and document what is in it. For LiDAR-inertial mapping candidates, check scan and IMU timestamps, frames, and calibration metadata.
- Run a reference configuration first, then replay the same input through the project interface. Save the dataset reference, configuration, and a resulting map and trajectory, or document the exact blocker.
- Define how to compare the map with independently measured reference terrain. Keep numerical pass/fail criteria open until reviewed.

## 3. Confirm the hardware and the acquisition-to-mapping contract

- Record the selected sensor and compute roles, timestamp and frame semantics, recording format, and data handoff in the [mapping architecture](architecture.md).
- Verify the stationary Jetson runtime and the ROS 2 Jazzy/ARM64 deployment assumptions in [JDR-52](https://uwjdr.atlassian.net/browse/JDR-52) and [JDR-47](https://uwjdr.atlassian.net/browse/JDR-47). A running container does not validate mapping.
- Replace recorded replay with real capture at the same interface and rerun bench checks before flight integration.

## 4. Validate the single-drone demonstration

After the standalone mapping path is reproducible and the aircraft integration has passed its safety and approval gates, evaluate a supervised survey end to end: capture, recover the recording, reconstruct, and compare to reference terrain.

## 5. Keep later extensions separate

Live mapping, continuous raw-data streaming, and multi-drone coordination are follow-on work. They do not gate the first demonstration.

The [previous SAR roadmap](https://github.com/RileyHop1/Lunar-Hopper/blob/665cfd7ad11caf90c4cba1583f458345bb0709cf/docs/software-roadmap.md) preserves the original development plan and diagram.
