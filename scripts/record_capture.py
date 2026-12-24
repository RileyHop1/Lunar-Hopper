import os
import subprocess
from datetime import UTC, datetime

o = "/oak/"
ir = "/image_rect"
ci = "/camera_info"


def main():
    now = datetime.now(tz=UTC).strftime("%Y%m%d_%H%M%S")
    output_path = os.path.join("bags", f"capture_{now}")
    os.makedirs("bags", exist_ok=True)
    try:
        subprocess.run(
            [
                "ros2",
                "bag",
                "record",
                "-s",
                "mcap",
                "-o",
                output_path,
                "--topics",
                f"{o}left{ir}",
                f"{o}right{ir}",
                f"{o}left{ci}",
                f"{o}right{ci}",
                f"{o}imu/data",
                "/tf_static",
            ],
            check=False,
        )
    except KeyboardInterrupt:
        print("\nRecording stopped.")


if __name__ == "__main__":
    main()
