"""Deploy a Lunar Hopper Docker image on the current machine.

Use the optional `tag` to choose an image version, `--local` to use the
Docker cache without pulling, and `--role` to select the image and
container pair. With no role, use the existing bench image.
"""

import argparse
import logging
import subprocess
import time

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
    """Parse the CLI arguments and pass them to update()."""
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "tag", nargs="?", help="Image tag (defaults to latest)"
    )

    parser.add_argument(
        "--local", help="Use a locally cached image", action="store_true"
    )

    parser.add_argument("--role", choices=DEPLOYMENTS, default="bench")

    args = parser.parse_args()
    update(args.tag, args.local, args.role)


def check_container_health(
    container_name, expected_image_id=None, grace_period=5
):
    time.sleep(grace_period)
    res = subprocess.run(
        ["docker", "inspect", "-f", "{{.State.Running}}", container_name],
        capture_output=True,
        text=True,
        check=True,
    )

    if res.returncode != 0:
        logger.error("encountered: %s on health check", res.stderr.strip())
        return False

    if res.stdout.strip() != "true":
        logger.error("Health check failed: %s is not running", container_name)
        return False

    if expected_image_id is not None:
        img_res = subprocess.run(
            ["docker", "inspect", "-f", "{{.Image}}", container_name],
            capture_output=True,
            text=True,
            check=True,
        )

        running_image_id = img_res.stdout.strip()

        if img_res.returncode != 0 or running_image_id != expected_image_id:
            logger.error(
                "Health check failed: %s running image %s != expected %s",
                container_name,
                running_image_id,
                expected_image_id,
            )
            return False

    return True


def deploy(image_ref, container_name):
    """Replace one named container with an image already on this machine.

    Args:
        image_ref: Full local image reference, including its tag.
        container_name: Exact name of the container to replace and restart.
    """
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
    """Check that the selected image is available, then deploy it.

    Args:
        tag: Image version. None or an empty value resolves to "latest".
        local: If true, inspect the local image instead of pulling it.
        role: "bench", "module", or "base-station". Selects both the
            image and the only container this call may replace.

    If a registry pull fails and the role is not running, try that
    role's stable tag. Use the cache first, then GHCR for non-bench roles.
    A non-bench local lookup or container launch failure is not retried.
    """
    image, container_name = DEPLOYMENTS[role]
    image_ref = f"{image}:{tag or 'latest'}"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )

    logger.info("Running update")

    pulling = not local
    try:
        if not local:
            subprocess.run(["docker", "pull", image_ref], check=True)
        else:
            subprocess.run(
                ["docker", "image", "inspect", image_ref],
                stdout=subprocess.DEVNULL,
                check=True,
            )

        id_res = subprocess.run(
            ["docker", "image", "inspect", "-f", "{{.Id}}", image_ref],
            capture_output=True,
            text=True,
            check=True,
        )

        expected_image_id = id_res.stdout.strip()

        pulling = False
        deploy(image_ref, container_name)

        if not check_container_health(
            container_name,
            expected_image_id=expected_image_id,
        ):
            logger.error("Health check failed for %s", container_name)
            return  # Might be better to raise here, I'm not sure yet.

        stable_ref = f"{image}:{STABLE_TAG}"
        subprocess.run(["docker", "tag", image_ref, stable_ref], check=True)
        logger.info("Promoted %s to %s", image_ref, stable_ref)
        logger.info("Successful update")

    except subprocess.CalledProcessError as e:
        logger.error("Command failed: %s, exit code %s", e.cmd, e.returncode)
        if role != "bench" and not pulling:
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

        if res.stdout.strip():
            if role != "bench":
                raise
            return

        stable_ref = f"{image}:{STABLE_TAG}"
        logger.warning("Trying stable fallback: %s", stable_ref)
        try:
            if role != "bench":
                try:
                    subprocess.run(
                        ["docker", "image", "inspect", stable_ref],
                        stdout=subprocess.DEVNULL,
                        check=True,
                    )
                except subprocess.CalledProcessError:
                    subprocess.run(["docker", "pull", stable_ref], check=True)

            deploy(stable_ref, container_name)
        except subprocess.CalledProcessError as e:
            logger.critical(
                "Recovery failed: %s, exit code %s", e.cmd, e.returncode
            )
            raise


if __name__ == "__main__":
    main()
