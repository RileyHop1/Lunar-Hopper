# Lunar Hopper software reference

**Status:** proposed design captured December 3, 2026. Identifiers refer to the [architecture diagram](architecture.md). Confirm hardware choices and freeze the interface contract before treating this as an implementation baseline.

## Payload: acquire and preserve data (A1–A6)

- **A1–A2:** Capture LiDAR point clouds and IMU samples. Unitree L2 is a candidate, not a procurement decision. Verify driver support, timestamp domains, units, per-point timing, and the LiDAR-to-IMU transform. Preserve capture timestamps, frame IDs, and calibration/configuration identifiers. A known recording can replace live input at this boundary.
- **A3–A4:** The Pi 5 owns the proposed mission and recorder lifecycle: precheck, record, finalize, and await transfer. The recording candidate is rosbag2 with MCAP. A closed recording includes sensor samples and the transforms and context required for replay.
- **A5–A6:** Keep lightweight mission status separate from bulk files. The discussion proposed ROS 2 Jazzy with Fast DDS for commands and status, and a Pico/UART heartbeat for independent payload health. Discovery, QoS, timeouts, and reset circuitry are not approved contracts. Wireless loss should not by itself destroy a local recording.

## Ground station: ingest, replay, evaluate (B1–B10)

- **B1–B3:** Use per-payload and per-mission identifiers. Post-flight transfer over local Wi-Fi using rsync over SSH is a candidate; the final retrieval policy remains open. Verify a completed recording against a manifest and checksums, persist it, then acknowledge receipt. Keep the source until verified acknowledgement; quarantine incomplete datasets instead of processing them as valid.
- **B4:** Evaluate FAST-LIO2 first on known-good LiDAR/IMU input; Point-LIO is an alternative. Compare the upstream reference run with replay through the project interface using the same data. Store the trajectory, local point cloud, and run configuration. A candidate algorithm or sensor vendor example is not evidence of Jazzy compatibility.
- **B5–B10 (follow-on):** Evaluate PCL/Generalized ICP for registration into a shared frame. Acceptance should consider overlap, convergence, and plausibility; a low residual alone is insufficient. Preserve rejected inputs and keep the last accepted map unchanged. The discussion proposed versioned PCD outputs, SQLite for metadata/provenance (not point storage), and RViz2 via PointCloud2 and TF. Retention and acceptance limits are open.

## Interface and deployment decisions

| Boundary | Proposed contract | Verify before freezing |
| --- | --- | --- |
| Driver/recording → mapping | LiDAR + IMU, capture time, frames, calibration/configuration | Message schema, units, clock alignment, replay and dropped-input behavior |
| Payload ↔ ground control | Commands, acknowledgement and health, identified by payload and mission | Namespace, QoS, discovery and authorization |
| Payload → ground files | Finalized recording, manifest and verified receipt | Selected retrieval method, retry behavior, durable ingest |
| Carrier (C1) ↔ payload | Optional health/state or abort request; flight controller retains authority | Compatible controller and independent recovery, evaluated separately from mapping |

The existing Jazzy/ARM64 Docker and CI setup remains the starting point. Separate payload and ground images are proposed; neither the final image split nor compatibility on the target Jetson has been demonstrated. Confirm exact Jetson model, OS/runtime, sensors, permissions, networking, persistent storage, and replay on real hardware. A successful container start is not a mapping result.

## Verification order

1. Replay a known recording and save a reproducible local map and trajectory or a specific blocker.
2. Compare the output with independently measured reference terrain. Keep GNSS out of the estimator and keep accuracy thresholds provisional until approved.
3. Verify time/frame conventions, calibration metadata, transfer integrity, duplicate handling, and preservation of inputs after failure.
4. Only then evaluate multi-recording registration, storage policies, or optional carrier integration separately. Nothing here constitutes flight qualification.
