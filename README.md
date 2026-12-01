# Lunar Hopper — Distributed Autonomous Terrain Mapping

Lunar Hopper is JDR's lunar-exploration-inspired senior engineering project for general terrain mapping. A lightweight Earth-based survey drone follows preplanned routes around a stationary mapping hub, collecting overlapping images and timestamped sensor data. The hub reconstructs the terrain. The initial demonstrator uses one drone; future work may extend the architecture to a swarm.

The project builds on the ROS 2 Jazzy development environment from the original search-and-rescue drone. See the [project overview](docs/README.md) for the new mission and prototype scope, and the [software roadmap](docs/software-roadmap.md) for open design decisions.

## Documentation

- [Documentation home](https://rileyhop1.github.io/Lunar-Hopper/) for available published versions.
- [Development documentation](https://rileyhop1.github.io/Lunar-Hopper/development/) for the project overview, software roadmap, and contributing guides.
- [Documentation source](docs/README.md) for the Markdown files in this repository.

## System overview

- **Survey drone:** An STM32-based flight controller runs autopilot firmware for sensor fusion, stabilization, waypoint navigation and failsafes. PX4 is preferred for ROS 2 integration, but firmware and board selection remain open.
- **Stationary mapping hub:** A Jetson Nano is the candidate for centralized SLAM and terrain reconstruction; verify runtime compatibility and performance.
- **Data link:** Stream camera observations and timestamped telemetry to the hub, with recording or buffering where practical. Flight control remains independent of the mapping link.
- **Development:** ROS 2 Jazzy, Docker, and the existing CI checks support the transition.

## Repository structure

```text
.
├── packages/                     # ROS 2 Jazzy workspace
│   ├── lunar_hopper_environment_test/      # Existing ROS 2 smoke tests
│   └── lunar_hopper_mapper/       # Planned basic package for the mapping hub
├── docker/
│   └── mission.Dockerfile         # ARM64 image build used as the Jetson starting point
├── deployment/                   # Deployment scripts and configuration
├── firmware/                     # Reserved for PX4 configuration and firmware work
├── scripts/
│   └── lint.py                    # Local and CI C++ checks
├── .github/
│   └── workflows/                 # ROS tests, documentation, and image publishing
├── docs/
│   ├── README.md                  # Lunar Hopper project overview
│   ├── environment/              # Development environment setup
│   └── software-roadmap.md        # Software milestones and dependencies
└── mkdocs.yml                    # Documentation site configuration
```

The basic mapper package setup is tracked in [JDR-55](https://uwjdr.atlassian.net/browse/JDR-55). The smoke-test package rename is tracked in [JDR-54](https://uwjdr.atlassian.net/browse/JDR-54).

## C++ checks

From the repository root in the Jazzy container, run `python3 scripts/lint.py packages` after building with compiler database generation enabled. See the [C++ linting guide](docs/cpp-linting.md) for tool installation, build commands, and formatting options.

## Build and deployment

Follow [the environment setup guide](docs/environment/README.md) to build the Jazzy workspace and run the existing tests. The current ARM64 build is the starting point for [Jetson deployment work](https://uwjdr.atlassian.net/browse/JDR-52).
