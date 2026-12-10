# Lunar Hopper software architecture

**Status: stereo mapping baseline selected for the bench prototype, December 9, 2026 (Pacific).** The OAK-D S2 USB is the selected sensor. Portable power and carrier selection are deferred. This diagram is a design, not hardware or flight verification.

![The stereo module records locally on a Pi 5 and hands completed recordings to the Jetson, which estimates motion and reconstructs 3D terrain offline.](assets/lunar-hopper-software-architecture.svg)

[Open the diagram](assets/lunar-hopper-software-architecture.svg) · [Editable Graphviz source](assets/lunar-hopper-software-architecture.dot) · [Detailed software reference](architecture-reference.md)

| Stage | Baseline |
| --- | --- |
| Acquire | OAK-D S2 USB provides synchronized left/right monochrome images and IMU samples. Preserve calibration, acquisition timestamps, and frame transforms. |
| Record | Raspberry Pi 5 runs ROS 2 Jazzy with the DepthAI ROS v3 driver candidate; records to local microSD using rosbag2/MCAP. |
| Transfer | Hand off a finalized recording and manifest after capture. Validate integrity on the ground station before processing. Transport is not frozen. |
| Track | Jetson Orin Nano replays the recording. ORB-SLAM3 is the first stereo / stereo-inertial candidate; its trajectory and sparse landmarks are not the terrain surface. |
| Reconstruct | A separate offline stage estimates dense stereo depth, fuses it using the estimated poses, and exports a local terrain point cloud. Evaluate surface error, coverage, and drift separately. |

First proof: one repeatable recording, one trajectory, and one dense terrain map or a specific reproducible blocker. No GNSS input to the estimator, no live image streaming, and no flight-control dependency. Pi-side sparse tracking and the Pico watchdog are optional. Preserve older LiDAR experiments as separate evidence, not as the active build path.
