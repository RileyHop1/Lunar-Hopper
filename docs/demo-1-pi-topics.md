# Demo 1: Pi camera recording

![One camera driver publishes Cam One and Cam Two. One rosbag2 recorder writes both topics to a single MCAP bag on the Pi microSD.](assets/demo-1-pi-topic-map.svg)

[Open the SVG diagram](assets/demo-1-pi-topic-map.svg) · [Download editable draw.io source](assets/demo-1-pi-topic-map.drawio)

**Pi image path only.** The two cameras are physical sensors inside one OAK-D S2. One ROS 2 driver publishes two image topics. One `rosbag2` recorder subscribes to both and writes one local MCAP recording. “Cam One” and “Cam Two” are working labels, not final topic names.

IMU and camera calibration are part of the full Demo 1 recording contract but are intentionally omitted from this image-path close-up. SQLite belongs on the Jetson and is not in this diagram. See [JDR-103](https://uwjdr.atlassian.net/browse/JDR-103) and [JDR-122](https://uwjdr.atlassian.net/browse/JDR-122).
