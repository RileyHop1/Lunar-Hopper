import argparse
import logging
import subprocess

logger = logging.getLogger(__name__)

# These deployed identifiers are retained for existing bench installations.
BENCH_IMAGE = "ghcr.io/rileyhop1/lunar-hopper-mission"
BENCH_CONTAINER_NAME = "lunar-hopper"
STABLE_TAG = "stable"
DEPLOYMENTS = {
    "bench": (BENCH_IMAGE, BENCH_CONTAINER_NAME),
    "module": ("ghcr.io/rileyhop1/lunar-hopper-module", "lunar-hopper-module"),
    "base-station": (
        "ghcr.io/rileyhop1/lunar-hopper-base-station",
        "lunar-hopper-base-station",
    ),
}


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("tag", nargs="?", help="Image tag (defaults to latest)")

    parser.add_argument(
        "--local", help="Use a locally cached image", action="store_true"
    )

    parser.add_argument("--role", choices=DEPLOYMENTS, default="bench")

    args = parser.parse_args()
    update(args.tag, args.local, args.role)


def deploy(image_ref, container_name):

    res = subprocess.run(
        [
            "docker",
            "ps",
            "-q",
            "-a",
            "--filter",
            f"name=^/{container_name}$",
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    if res.stdout.strip():
        subprocess.run(["docker", "stop", container_name], check=True)
        subprocess.run(["docker", "rm", container_name], check=True)
    subprocess.run(
        [
            "docker",
            "run",
            "-d",
            "--pull=never",
            "--name",
            container_name,
            image_ref,
        ],
        check=True,
    )


def update(tag="latest", local=False, role="bench"):
    image, container_name = DEPLOYMENTS[role]
    image_ref = f"{image}:{tag or 'latest'}"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    logger.info("Running update")

    try:
        if not local:
            subprocess.run(["docker", "pull", image_ref], check=True)
        else:
            subprocess.run(
                ["docker", "image", "inspect", image_ref],
                stdout=subprocess.DEVNULL,
                check=True,
            )

        deploy(image_ref, container_name)
        logger.info("Successful update")

    except subprocess.CalledProcessError as e:
        logger.error("Command failed: %s, exit code %s", e.cmd, e.returncode)
        if role != "bench":
            raise

        res = subprocess.run(
            [
                "docker",
                "ps",
                "-q",
                "--filter",
                f"name=^/{container_name}$",
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        if not res.stdout.strip():
            try:
                # Fallback assumes a locally cached stable bench image.
                deploy(f"{image}:{STABLE_TAG}", container_name)

            except subprocess.CalledProcessError as e:
                logger.critical(
                    "Recovery failed: %s, exit code %s", e.cmd, e.returncode
                )
                raise


if __name__ == "__main__":
    main()
