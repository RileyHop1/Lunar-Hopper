# Production release

Use **Promote Development to main** in GitHub Actions after reviewing the release. It moves production to the exact tested commit without a squash, rebase, merge commit, or force-push.

## One-time setup

- Put the workflow on the default branch (`main`) through an approved release first. GitHub does not accept a manual dispatch until the workflow exists on the default branch.
- Configure a `production` environment with a required reviewer and restrict deployment branches to `main`. Store `RELEASE_APP_CLIENT_ID` as an environment variable and `RELEASE_APP_PRIVATE_KEY` as an environment secret.
- Install a dedicated GitHub App for this repository only with Contents: Read and write. If production requires a PR, authorize the app for the **main** promotion only. The existing protection covers both branches, so do not grant an app a shared bypass that would also weaken `Development`. Do not use a maintainer's personal token. Keep workflow-file updates on the separately reviewed manual release path rather than giving this app Workflows: write.
- Use the app token for the actual push. A push with the default Actions token would not trigger the existing image-publishing workflow. See [GitHub's token behavior](https://docs.github.com/en/actions/concepts/security/github_token).

## Release a commit

1. Review the proposed release and copy the full SHA at the tip of `Development`. Wait for the **ROS 2 tests** workflow triggered by that branch push, including Ruff, to pass.
2. Open **Actions → Promote Development to main → Run workflow**. Select `main`, enter that SHA, and obtain the production environment approval.
3. The job refuses a stale SHA, missing or failed CI, or a non-fast-forward update. If it stops, resolve the blocker rather than forcing the branch.
4. After it succeeds, confirm `main` points to the selected SHA and check **Build and publish Lunar Hopper ARM64 images** for that commit. Publishing does not deploy to a device or promote a `stable` tag. If new work lands on `Development` afterward, it should be ahead of `main`, not diverged.

## Test the release workflow with a docs-only change

Merge the reviewed docs PR into `Development`, then wait for the **ROS 2 tests** push run on that exact commit. Use its full SHA, not the PR branch SHA, as `release_sha`. After approval, confirm the promotion moved `main` to the same SHA, then check the image-publishing run and the updated stable GitHub Pages version. This still advances production and publishes images; it does not run `update.py` on a device. For a no-change guard test, enter the already-shared SHA when both branches match.
