# Lunar Hopper documentation

## Introduction

JDR's senior engineering project, **Lunar Hopper — Distributed Autonomous Terrain Mapping**, draws inspiration from lunar exploration but targets general terrain surveying with lightweight aerial robots. The revised concept distributes sensing and flight control to a drone and computationally intensive mapping to a stationary hub.

The drone follows a preplanned survey route around the home station, collecting overlapping camera images and timestamped sensor data. An STM32-based flight controller runs autopilot firmware for local state estimation and control. PX4 is preferred for ROS 2 integration, subject to hardware and integration testing. A Jetson Nano at the home station is the candidate for centralized SLAM and terrain reconstruction. Live transmission is the proposed primary data path, with local recording or buffering where practical.

[Firefly Aerospace’s Blue Ghost mission](https://www.nasa.gov/news-release/touchdown-carrying-nasa-science-fireflys-blue-ghost-lands-on-moon/) provides context for lunar surface science. [Intuitive Machines’ Grace hopper](https://www.nasa.gov/mission/polar-resources-ice-mining-experiment-1-prime-1/) is a reference for the planned use of hops to reach additional survey sites.

Read [Why we switched to Lunar Hopper](why-lunar-hopper.md) for the story behind the project.

## Project goals

- Demonstrate local stabilization, sensor fusion and preplanned route execution on a low-cost drone.
- Deliver time-aligned camera observations and telemetry to the stationary mapping hub.
- Estimate the survey trajectory with SLAM and reconstruct terrain elevations, retaining source observations for review.
- Design interfaces around vehicle identifiers and coordinate frames so future drones can contribute to a shared map.

## Prototype scope

The Earth-based demonstrator targets one drone and one stationary hub. Begin with bench and manual-flight capture tests, then demonstrate supervised execution of a preplanned survey route and reconstruction of a measurable terrain map. Multi-drone flight and coordination are future work, not prototype acceptance criteria. A drone budget of approximately $150 is an aspirational target, not a verified bill of materials; payload, flight time, sensor quality and compatibility may require revision. The existing [hardware plan](https://uwjdr.atlassian.net/browse/JDR-58) and [carrier selection](https://uwjdr.atlassian.net/browse/JDR-59) need review against the revised concept.

The ROS 2 Jazzy workspace, Docker setup, and existing tests carry forward. See the [software roadmap](software-roadmap.md) for the migration work and open decisions.

## Start here

New to the project? Follow [Setting Up Your Environment](environment/README.md) to prepare your development machine.

1. Read the introduction above and the [repository README](https://github.com/RileyHop1/Lunar-Hopper) for the project and code layout.
2. Read the [software roadmap](software-roadmap.md) for goals, current work, and open decisions.
3. Follow the [Git conventions](git-conventions.md) for branches, commits, and pull requests.
4. Follow the [software development conventions](software-development-conventions.md) for interface documentation, tests, implementation, and review.
5. Follow the conventions for the language you are writing. [C++](cpp-conventions.md) · [Python](python-conventions.md)

For Jetson bench setup, see [Legacy Jetson Nano bring-up](environment/legacy-jetson-nano.md) and [Mission image deployment and startup](deployment/mission-image.md).

## Proposed website sections

This is a provisional navigation structure for team review. Entries marked planned describe pages to develop.

| Section | What readers should find | Current material |
| --- | --- | --- |
| Project overview | Purpose, goals, scope, and mission workflow | This home page |
| Getting started | Required tools, local setup, container builds, first ROS run, and troubleshooting | [Environment setup](environment/README.md) |
| Architecture and interfaces | System diagram, package structure, message definitions, and design decisions | [Software roadmap](software-roadmap.md) (architecture and interfaces to be validated) |
| Development guide | Git workflow, documentation-first development, testing workflow, naming, and formatting | [Git](git-conventions.md), [development](software-development-conventions.md), [C++](cpp-conventions.md), and [Python](python-conventions.md) conventions |
| Simulation and testing | Simulation setup, test commands, scenarios, and results | Practical guides planned |
| Deployment and operation | Prototype setup and operation, health checks, and map and data retrieval | [Mission image deployment](deployment/mission-image.md); health checks and map retrieval planned |
| Roadmap and project status | Major goals, dependencies, open decisions, and verified progress | [Software roadmap](software-roadmap.md) |

## Previous project documentation

The following working documents describe the original search-and-rescue mission and preserve the context for earlier design and test decisions. The Lunar Hopper transition is tracked in [JDR-51](https://uwjdr.atlassian.net/browse/JDR-51).

- **PRD_SAR_DRONE.docx** describes user needs, product goals, scope, constraints, and proposed release criteria.
- **DESIGN_SPEC_SAR_DRONE.docx** describes system responsibilities, architecture, interfaces, and implementation details to develop.
- **TEST_PLAN_SAR_DRONE.docx** describes test configurations, scenarios, evidence, and staged validation.

## Adding and maintaining documentation

- Put project documentation in this folder using descriptive lowercase filenames with hyphens.
- Begin each document with its purpose and enough context for a new teammate.
- Link new documents from this README with a short description.
- Use relative Markdown links between repository files so they work across branches and checkouts.
- Keep each convention in its dedicated document and link to it from related guides.
- Distinguish agreed decisions, proposals, and open questions.
- Update documentation with the behavior or interface change it describes.
- Include prerequisites, commands, and expected results in setup or verification instructions.
- Cite external references and record relevant decisions so teammates can trace their context.
- Review documentation through the branch and PR process described in the Git conventions.

These Markdown files supply the GitHub Pages documentation website.
