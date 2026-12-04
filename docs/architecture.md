# Mapping architecture

Status: working direction for team review. This page defines the first software proof and separates pending design decisions from implemented behavior.

## First proof: recorded input to a reviewable map

```text
Representative sensor recording
  -> replay and input validation
  -> ground-station mapping
  -> 3D terrain map and associated trajectory
  -> comparison with independently measured reference terrain
```

Start on the bench with a known input. Record the dataset, configuration, and results so another teammate can repeat the run. A successful replay shows the data path works; it does not by itself establish accuracy, flight readiness, or a verified sensor choice.

## Hardware and software boundaries

| Boundary | Working role | Still to confirm |
| --- | --- | --- |
| Flight controller | Keep aircraft control independent of the mapping and transfer path. | Supported carrier hardware and approved integration. |
| Airborne acquisition | Capture and retain timestamped terrain measurements with the metadata needed to interpret them. | Sensor and compute selection, message types, time base, frames, calibration, recording format. |
| Capture to ground | Deliver a complete recording for post-flight processing. Recorded replay substitutes for the airborne producer during the first software proof. | Retrieval method, failure behavior, and how transfer completeness is verified. |
| Ground mapping | Use a stationary Jetson-class host as the working direction for reconstruction and review. | Board/runtime compatibility, mapping implementation, output format, and resource limits. |
| Evaluation | Compare the result against a separately measured reference. | Test fixture, metrics, and acceptance values. |

When the team confirms the hardware loop, record the selected devices, interfaces, and validation evidence here. Do not treat a candidate device or an illustrative diagram as an approved purchase.

## Out of scope for the first proof

Live mapping, continuous raw-data streaming, and multi-drone coordination are not prerequisites. Earlier removable airborne-mapper and live-camera-stream concepts are historical design iterations, not current implementation instructions.

See the [software roadmap](software-roadmap.md) for the order of work and the [environment guide](environment/README.md) for the existing ROS 2 development checks.
