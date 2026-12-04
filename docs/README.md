# Lunar Hopper documentation

## Introduction

JDR's senior engineering project, **Lunar Hopper — Distributed Autonomous Terrain Mapping**, draws inspiration from lunar exploration but targets general terrain surveying with lightweight aerial robots. The revised concept distributes sensing and flight control to a drone and computationally intensive mapping to a stationary hub.

The current working direction separates survey data acquisition from post-flight terrain mapping at a stationary ground station. The first software proof starts with a representative recording, without requiring the aircraft, live streaming, or a final sensor selection. The [mapping architecture](architecture.md) identifies the hardware and interface choices still to confirm.

[Firefly Aerospace’s Blue Ghost mission](https://www.nasa.gov/news-release/touchdown-carrying-nasa-science-fireflys-blue-ghost-lands-on-moon/) provides context for lunar surface science. [Intuitive Machines’ Grace hopper](https://www.nasa.gov/mission/polar-resources-ice-mining-experiment-1-prime-1/) is a reference for the planned use of hops to reach additional survey sites.

Read [Why we switched to Lunar Hopper](why-lunar-hopper.md) for the story behind the project.

## Project goals

- Reproduce a recording-to-map workflow with a known dataset.
- Keep flight control separate from acquisition, transfer, and mapping.
- Evaluate the resulting 3D terrain map against an independent reference.

## Prototype scope

Start with bench replay, then validate acquisition on the selected hardware. Integrate flight only after the necessary checks and approvals. The Earth-based demonstrator targets one drone and one stationary ground station. Live mapping and multi-drone coordination are future work, not acceptance criteria for the first proof.

The ROS 2 Jazzy workspace, Docker setup, and existing tests carry forward. See the [software roadmap](software-roadmap.md) for sequencing.

## Start here

New to the project? Follow [Setting Up Your Environment](environment/README.md) to prepare your development machine.

1. Read the introduction above and the [repository README](https://github.com/RileyHop1/Lunar-Hopper) for the project and code layout.
2. Read the [software roadmap](software-roadmap.md) for goals, current work, and open decisions.
3. Follow the [Git conventions](git-conventions.md) for branches, commits, and pull requests.
4. Follow the [software development conventions](software-development-conventions.md) for interface documentation, tests, implementation, and review.
5. Follow the conventions for the language you are writing. [C++](cpp-conventions.md) · [Python](python-conventions.md)

For Jetson bench setup, see [Legacy Jetson Nano bring-up](environment/legacy-jetson-nano.md) and [ARM64 bench image deployment and startup](deployment/mission-image.md).

## Proposed website sections

This is a provisional navigation structure for team review. Entries marked planned describe pages to develop.

| Section | What readers should find | Current material |
| --- | --- | --- |
| Project overview | Purpose, goals, scope, and mission workflow | This home page |
| Getting started | Required tools, local setup, container builds, first ROS run, and troubleshooting | [Environment setup](environment/README.md) |
| Architecture and interfaces | System diagram, package structure, message definitions, and design decisions | [Mapping architecture](architecture.md) |
| Development guide | Git workflow, documentation-first development, testing workflow, naming, and formatting | [Git](git-conventions.md), [development](software-development-conventions.md), [C++](cpp-conventions.md), and [Python](python-conventions.md) conventions |
| Simulation and testing | Simulation setup, test commands, scenarios, and results | Practical guides planned |
| Deployment and operation | Prototype setup and operation, health checks, and map and data retrieval | [ARM64 bench image deployment](deployment/mission-image.md); health checks and map retrieval planned |
| Roadmap and project status | Major goals, dependencies, open decisions, and verified progress | [Software roadmap](software-roadmap.md) |

## Historical designs

An early Lunar Hopper design flew the mapping computer; a later proposal used live camera streaming to a ground station. Both are historical concepts rather than the current baseline.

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
