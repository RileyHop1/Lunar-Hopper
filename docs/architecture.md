# Lunar Hopper software architecture

**Status: working design for review.** The hardware loop and interface contracts are not frozen. The diagram shows the proposed end state, not installed hardware or the acceptance criteria for the first demo.

![Proposed Lunar Hopper architecture: a detachable Pi-based recorder delivers sensor recordings to a Jetson ground station; optional carrier integration is separated.](assets/lunar-hopper-software-architecture.svg)

[Open the diagram](assets/lunar-hopper-software-architecture.svg) · [Editable Graphviz source](assets/lunar-hopper-software-architecture.dot) · [Detailed software reference](architecture-reference.md)

## First proof: recorded input to a reviewable map

```text
Representative LiDAR + IMU recording
  -> replay and input validation
  -> ground-station mapping
  -> trajectory and local 3D terrain map
  -> comparison against independent reference terrain
```

The mapping estimator does not consume GNSS. The Earth prototype may use GNSS separately for carrier operation or ground-truth collection. A successful replay is a software integration result, not proof of map accuracy or flight readiness. Start with one recording; live mapping, map stitching across vehicles, and autonomous flight are not prerequisites.

## Proposed system boundary

| Diagram region | Working design | What still needs agreement or evidence |
| --- | --- | --- |
| A · Detachable payload | Raspberry Pi 5 running ROS 2 Jazzy: acquisition, calibration context, mission state, and local recording. A Pico is proposed as a separate watchdog, not the estimator. | Selected sensor and driver, time base and frames, recording format, and which watchdog functions are needed. |
| B · Ground station | A Jetson-class host ingests complete recordings, replays them into LiDAR–inertial mapping, and saves a local map and trajectory. | Exact compute target and compatibility, replay acceptance, retrieval and receipt protocol, and evaluation method. |
| C · Carrier | Flight control remains independent of the mapping pipeline. A compatible telemetry or health interface is conditional. | Carrier selection and any optional integration; no autonomous recovery or flight-readiness claim. |

The proposed data path is local recording followed by ground processing. Put bulk recording transfer and mission status on separate interfaces. Point-cloud alignment, map cataloging and versioning in the diagram are subsequent integration work, not proof-of-concept gates. Earlier airborne-mapper and live-camera-stream designs are historical iterations.

When the team locks the hardware loop, record the selected devices, interface contracts, and verification evidence here. See the [software roadmap](software-roadmap.md) and [environment guide](environment/README.md).
