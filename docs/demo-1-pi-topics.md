# Demo 1: Pi camera recording

![One camera driver publishes Cam One and Cam Two. One rosbag2 recorder writes both topics to a single MCAP bag on the Pi microSD.](assets/demo-1-pi-topic-map.svg)

[Open the SVG diagram](assets/demo-1-pi-topic-map.svg) · [Download editable draw.io source](assets/demo-1-pi-topic-map.drawio)

## What each box does

| Box | What it does | Why it is separate |
| --- | --- | --- |
| OAK-D S2 stereo camera | Captures the left and right views and sends them to the Pi over USB 3. | The two cameras are sensors inside one device, not two ROS nodes. |
| Cam Driver | One ROS 2 node publishes both timestamped image streams. | The recorder can subscribe without knowing how to communicate with the camera over USB. |
| rosbag2 recorder | Subscribes to both image topics and records them together. | One recording preserves both streams for replay. No relay node or second recorder is needed. |
| One MCAP bag | Stores the recording locally on the Pi's microSD. | The Pi does not need a network connection during capture. A finalized bag can be copied later. |

Cam One is the left image stream; Cam Two is the right. The arrows represent ROS topics, and the labels are working names rather than a frozen topic contract.

IMU and camera calibration are part of the full Demo 1 recording contract but are intentionally omitted from this image-path close-up. SQLite belongs on the Jetson and is not in this diagram. See [JDR-103](https://uwjdr.atlassian.net/browse/JDR-103) and [JDR-122](https://uwjdr.atlassian.net/browse/JDR-122).
