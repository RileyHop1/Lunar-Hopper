# Deploy to the Pi or Jetson

Publishing puts an image in GitHub Container Registry (GHCR). Running `scripts/update.py` on a device pulls and launches that image on that device. The two steps are separate.

## Choose the image

| Role | Target | GHCR image | Docker container name |
| --- | --- | --- | --- |
| `module` | Pi payload | `ghcr.io/rileyhop1/lunar-hopper-module` | `lunar-hopper-module` |
| `base-station` | Ground Jetson | `ghcr.io/rileyhop1/lunar-hopper-base-station` | `lunar-hopper-base-station` |
| `bench` | ARM64 environment checks | `ghcr.io/rileyhop1/lunar-hopper-mission` | `lunar-hopper` |

The module and base-station images currently check that their ROS environment starts and then exit. They do not yet run the recorder or mapper. The separate [bench image](mission-image.md) is for setup checks.

## Publish from GitHub

- A PR builds and smoke-tests the module and base-station images without publishing them.
- An approved [production release](production-release.md) moves the verified commit to `main`. A successful **Build and publish Lunar Hopper ARM64 images** run on `main` pushes the bench and both device images to GHCR with the commit SHA and `latest` tags. It does not publish `stable`.

Use the full published commit SHA for a reproducible test. Wait for the publishing run to finish before trying to pull that tag.

## Run on the device

Use an ARM64 Linux host with Docker running, Python 3 available, and an up-to-date project checkout. If the registry requires authentication, sign in on the device. Use the same account and privilege context for Docker and the updater. The updater can remove and replace the named container, so do not store anything you need only in its writable layer.

From the repository root, run only the command for the host you are testing:

```bash
# Set this to the actual commit SHA published by GitHub Actions.
TAG=YOUR_PUBLISHED_COMMIT_SHA

# On the Pi:
python3 scripts/update.py --role module "$TAG"
docker logs lunar-hopper-module

# On the Jetson:
python3 scripts/update.py --role base-station "$TAG"
docker logs lunar-hopper-base-station
```

Check `docker ps -a` for the container state. The current stand-ins should report their role and ROS package location in the logs and exit with code 0. That is a smoke check, not evidence that recording or mapping is running. Omitting the tag selects `latest`; omitting the role selects `bench`. `scripts/startup.py` still starts the bench role only; it is not a device boot service.

To test an unpublished module image locally:

```bash
docker build -f docker/module.Dockerfile \
  -t ghcr.io/rileyhop1/lunar-hopper-module:dev .
python3 scripts/update.py --local --role module dev
```

For the base station, use `docker/base-station.Dockerfile`, the `lunar-hopper-base-station` image, and `--role base-station`. The Docker tag must match the role's full GHCR image name even when it is only local.

## What happens when a pull fails

For the module and base station, a failed registry pull leaves an already-running container alone and reports an error. If that role is stopped or absent, the updater tries its own cached `:stable` image first, then tries GHCR. If neither is available, it reports the failure without removing a container. This fallback does not apply to an unsuccessful local lookup or a failed launch for those roles.

A launch command succeeding does not validate service health. Automatic validation and promotion to `stable` are tracked in [JDR-100](https://uwjdr.atlassian.net/browse/JDR-100).
