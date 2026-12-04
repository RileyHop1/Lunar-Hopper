# Lunar Hopper — Distributed Autonomous Terrain Mapping

Lunar Hopper is JDR's lunar-exploration-inspired senior engineering project for Earth-based terrain mapping. The working direction is a single aircraft that records survey data and a stationary ground hub that reconstructs terrain after the survey. The first software proof uses recorded input on the bench; multi-drone coordination is future work.

The project builds on the ROS 2 Jazzy development environment from the original search-and-rescue drone. See the [project overview](docs/README.md) for the new mission and prototype scope, and the [software roadmap](docs/software-roadmap.md) for open design decisions.

## Documentation

- [Documentation home](https://rileyhop1.github.io/Lunar-Hopper/) for available published versions.
- [Development documentation](https://rileyhop1.github.io/Lunar-Hopper/development/) for the project overview, software roadmap, and contributing guides.
- [Mapping architecture](docs/architecture.md) for the current working direction and the interfaces still to confirm.
- [Documentation source](docs/README.md) for the Markdown files in this repository.

## System overview

- **Survey drone:** Flight control remains independent of mapping. The payload records timestamped observations for later processing.
- **Ground station:** A stationary Jetson-class host is the working direction for reconstruction and comparison against reference terrain. Runtime compatibility is still to be verified.
- **First software proof:** Replay representative data and produce a reviewable 3D map without relying on a live aircraft or a streaming link.
- **Development:** The ROS 2 Jazzy workspace, Docker environment, and CI checks carry forward from the earlier project.

## Repository structure

```text
.
├── packages/                     # ROS 2 Jazzy workspace
│   └── lunar_hopper_environment_test/      # Existing ROS 2 smoke tests
├── docker/
│   └── mission.Dockerfile         # Shared ARM64 bench image (legacy filename)
├── deployment/                   # Reserved for deployment configuration
├── firmware/                     # Reserved for PX4 configuration and firmware work
├── scripts/
│   ├── lint.py                    # Local and CI C++ checks
│   ├── startup.py                 # Bench-image startup wrapper
│   └── update.py                  # Bench-image updater
├── .github/
│   └── workflows/                 # ROS tests, documentation, and image publishing
├── docs/
│   ├── README.md                  # Lunar Hopper project overview
│   ├── environment/              # Development environment setup
│   └── software-roadmap.md        # Software milestones and dependencies
└── mkdocs.yml                    # Documentation site configuration
```

The planned mapper package is tracked in [JDR-55](https://uwjdr.atlassian.net/browse/JDR-55). The smoke-test package rename is tracked in [JDR-54](https://uwjdr.atlassian.net/browse/JDR-54).

## C++ checks

From the repository root in the Jazzy container, run `python3 scripts/lint.py packages` after building with compiler database generation enabled. See the [C++ linting guide](docs/cpp-linting.md) for tool installation, build commands, and formatting options.

## Build and deployment

Follow [the environment setup guide](docs/environment/README.md) to build the Jazzy workspace and run the existing tests. The current ARM64 bench image (`lunar-hopper-mission`) is the starting point for [Jetson deployment work](https://uwjdr.atlassian.net/browse/JDR-52). It is not a dedicated Pi module image or a running mapping service. The planned split is a Pi module image for capture and recording, and a Jetson ground-station image for offline mapping.
