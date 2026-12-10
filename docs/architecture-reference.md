# Lunar Hopper software reference

**Status:** stereo mapping design baseline, December 9, 2026 (Pacific). See the [software map](architecture.md). Interfaces and package versions are candidates pending replay and hardware checks.

## Module: capture and record

- Use the OAK-D S2 USB monochrome stereo pair and built-in IMU through the [DepthAI ROS v3 driver for Jazzy](https://docs.luxonis.com/software-v3/depthai/ros/driver). The center RGB stream is not required. Connect over USB 3 to the Pi 5.
- Record synchronized left/right images, paired camera calibration, IMU, and required static transforms to rosbag2/MCAP on local microSD. Preserve acquisition timestamps, sensor rates, units, calibration provenance, and frame IDs. Specify topic names, types, QoS, frame conventions, and stale/drop behavior in [JDR-103](https://uwjdr.atlassian.net/browse/JDR-103).
- Precheck, record, finalize, and preserve the source until ground intake has verified it. Keep file transfer separate from any status messages. Live streaming is not required. If onboard sparse tracking is tested later, logging has priority. The Pico watchdog is optional, not part of the sensor path.

## Ground station: ingest, replay, reconstruct

- Jetson Orin Nano with local NVMe storage: verify the completed recording and manifest, persist the input, then replay it. Keep raw inputs and mapper configuration so a run can be reproduced. A transport choice is not required for the first offline replay.
- In [JDR-118](https://uwjdr.atlassian.net/browse/JDR-118), smoke-test an ORB-SLAM3 candidate on known stereo input, then validate the IMU timing and initialization separately. Save the estimated trajectory and sparse landmarks. Keep the ground-side topic and frame design in [JDR-102](https://uwjdr.atlassian.net/browse/JDR-102).
- Reconstruct a dense local surface separately using rectified stereo depth and estimated camera poses. Score surface error, coverage, and trajectory drift separately against independent references. No GNSS or simulator truth in the estimator. Multi-run stitching, cataloging, and onboard mapping are follow-on work.

## Verification

1. Verify capture playback, calibration, time alignment, and output topics on one recording.
2. Record a trajectory and a dense terrain cloud, or document the first reproducible blocker. Sparse tracking alone is not a map-quality result.
3. Run the measured-terrain check ([JDR-76](https://uwjdr.atlassian.net/browse/JDR-76)) and later Gazebo integration ([JDR-115](https://uwjdr.atlassian.net/browse/JDR-115)) independently of carrier selection.
4. Measure module power draw ([JDR-121](https://uwjdr.atlassian.net/browse/JDR-121)) before selecting portable power. This design does not qualify a carrier or a flight.

Unitree/Point-LIO and FAST-LIO2 work remains historical or alternate-path evidence, not a requirement for the stereo build.
