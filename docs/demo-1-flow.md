# Demo 1: From camera recording to terrain map

**Target:** Ready by Monday, January 4, 2027, the first day of UW Tacoma winter quarter. Track the demo in [JDR-122](https://uwjdr.atlassian.net/browse/JDR-122).

## What we'll show

```text
OAK-D S2 → Pi 5 → one finalized MCAP bag
                     ↓ copy the bag as a file
Jetson → replay → estimated trajectory + dense terrain cloud
          ↳ SQLite catalog: where the bag and outputs live
```

1. **Capture on the Pi.** With the module on bench power, start the camera driver and recorder. Make one short pass over a small terrain patch. Record both image topics, their calibration, IMU samples, and the frame transforms needed for replay. Stop the recorder cleanly so it produces one complete rosbag2 recording in MCAP format.
2. **Move the recording.** Copy the finalized bag directory, including its metadata, to the Jetson. Check that the copy opens and that the expected streams are present. No live ROS connection between the Pi and Jetson is needed.
3. **Replay on the Jetson.** Play the bag so its topics appear locally. Use the visual tracker to estimate the camera trajectory, then build a dense terrain cloud from stereo depth and those estimated poses. Preserve raw IMU for later fusion; onboard fusion is not needed. Sparse landmarks alone do not count as the terrain map.
4. **Catalog and show the run.** Keep one SQLite row on the Jetson with the run ID, bag path, replay status, and map path once it exists. During the demo, look up that row and open the resulting terrain cloud. SQLite stores the paths, not the images or the point cloud.

## Jetson: what each box does

![Jetson workflow. Bag playback feeds the mapper through ROS topics. Separately, a Python script starts the run and updates the SQLite catalog.](assets/demo-1-jetson-workflow.svg)

| Box | What it does | Why it is separate |
| --- | --- | --- |
| Finalized MCAP bag | Holds the original recording copied from the Pi. | Preserve the source so we can rerun it without recapturing data. |
| rosbag2 player | The `ros2 bag play` command starts a player node that republishes recorded streams as local ROS topics. | The mapper can consume the replay without a live connection to the Pi. |
| SLAM and reconstruction | The tracker estimates camera poses; reconstruction uses those poses and stereo depth to build the terrain surface. | A trajectory or sparse landmarks alone do not constitute the terrain map. |
| Trajectory and terrain cloud | The saved output files on the Jetson. | Inspect or compare the results without replaying the input. |
| Python run script | Takes one finalized bag path, registers the run, starts the mapper and playback, and records success or failure. | One explicit entry point is enough for Demo 1. No database watcher or custom ROS node is needed. |
| SQLite run catalog | One row holds the bag path, output file paths, and status. | It keeps the raw input and outputs findable without storing the image or point-cloud data twice. |

Solid arrows show the data path. Dashed arrows show what the script starts or updates. SQLite does not feed data into SLAM or trigger processing.

## Evidence to save

- The original bag and replay steps.
- The estimated trajectory and one viewable dense terrain cloud, plus a screenshot or output link.
- The SQLite entry that points to both the recording and the map, and any known limitations.

If parts or setup block the run, record the first reproducible blocker. A public stereo dataset can unblock software work, but it does not substitute for showing a recording from our Pi. This is a bench milestone: no flight, battery selection, live streaming, or dashboard is required.
