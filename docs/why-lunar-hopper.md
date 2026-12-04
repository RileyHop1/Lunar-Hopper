# Why we switched to Lunar Hopper

We started with a search-and-rescue drone. We thought it would be a genuinely cool capstone. We could build a drone that would cover a search area and use onboard sensors to help spot someone who needed help. It gave us a reason to learn flight control, robotics software, and sensing as parts of one system.

Then one of our project mentors showed us what NASA and its industry partners were working on for the Moon. The idea that got us talking was [Grace, Intuitive Machines’ Micro Nova Hopper](https://www.nasa.gov/mission/polar-resources-ice-mining-experiment-1-prime-1/). Grace was designed to hop into a permanently shadowed crater and take measurements there. A single move could put the instruments somewhere with an entirely different view.

That sent our capstone planning in a new direction. *What could we learn about a patch of terrain if we could pick up our sensors and hop to a better spot?* We’re all space enthusiasts, so that question stuck. It also gave us a more original problem to work on and a result other teams could build on. The initial concept used a detachable mapping module that could be picked up, moved, and used on its own. That concept led to the current distributed approach.

## What we’re building

**Lunar Hopper** is now a lunar-inspired, Earth-based distributed autonomous terrain mapping demonstrator. Instead of flying the Jetson computer, a small survey drone carries lightweight sensors and runs local autopilot firmware while a stationary Jetson hub reconstructs terrain from the observations. The current working direction makes recorded replay and post-flight reconstruction the first software proof; live transmission is not required. The initial demonstration uses one drone, with a future multi-drone architecture in mind. This is an Earth-based analog, not a claim that rotorcraft could fly on the Moon.

The search-and-rescue plan gave us a head start on flight control and the ROS 2 development setup. Now we get to use that work to find out how much a new viewpoint can add to the map.

See the [project overview](README.md) for the demonstrator’s scope and the [software roadmap](software-roadmap.md) for what we’re planning next.
