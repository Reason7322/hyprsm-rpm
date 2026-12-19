# hyprsm-rpm - Project Status

## Current milestone

RPM packaging of hyprsm 0.1.0 plus update automation (branch qwen/rpm-packaging).

## Last known-good state

- hyprsm.spec packages hyprsm 0.1.0 from the vendored upstream tarball,
  pinned to commit 6e13e7e1e1481e2ec6657d4ae67435387e1ac635 (upstream has
  no tags). build.sh builds with a repo-local rpmbuild topdir.
- ./build.sh on Fedora 45 (2026-12-19) produced
  hyprsm-0.1.0-1.fc45.x86_64.rpm plus debuginfo/debugsource and SRPM,
  with no unpackaged-file warnings.
- Package verified: correct file list (/usr/bin/hyprsm,
  hyprsm.desktop, license, README); auto-dependencies
  libhyprtoolkit.so.8 / libhyprutils.so.13 are satisfiable from fc45;
  extracted binary runs `hyprsm --help` with exit 0. RPM is unsigned.
  GUI runtime launch was NOT performed (outside mission scope).
- Build prerequisites rpm-build and hyprtoolkit-devel were installed
  by Reason with explicit approval for this mission.
- Update automation added: .github/workflows/hyprsm-rpm.yml follows the
  HyprFM-RPM pattern (fedora:45 container, gh/jq, sha256 sidecar, auto-publish
  to private releases). Triggers:
  daily schedule, workflow_dispatch, push to main, PR validation. NOT yet
  test-run; schedule requires the workflow on default branch (main).
- CI verified end-to-end after PR #2 merge (run 50520957164 success):
  published rpm-0.1.0-6e13e7e-1.fc45 with sha256 sidecar. hyprtoolkit-devel
  comes from the public lionheartp/Hyprland COPR; the workflow now installs
  that repo file in the build container.
- DNF-mirror update path added (pending merge/test): date-based RPM Release
  (upstream commit date) so NVRs strictly increase; release tag scheme is now
  rpm-<version>-<YYYYMMDD>.fc45. hyprsm-sync.sh mirrors the latest release
  into a local file:// DNF repo (HyprFM pattern); repo/service/timer examples
  included. Older releases rpm-0.1.0-6e13e7e-1.fc45 and v0.1.0 use the old
  scheme and can be deleted.
- Live-verified on Reason's machine: PRs #3/#4 merged; repo file installed,
  hyprsm-sync.sh verified (sha256 + NVR + mirror), and dnf upgraded
  0.1.0-1.fc45 -> 0.1.0-20261219.fc45 from hyprsm-private. README rewritten
  in the HyprFM-RPM style (user install steps, mirror setup, files table,
  limitations); includes the corrected timer install line.
- Reason's timer is enabled (next run daily midnight CET). Reason made the
  repository public; hyprsm-sync.sh reverted to anonymous curl (HyprFM
  pattern, re-tested against the public repo) and README wording updated
  accordingly (no GitHub account required).

## Current owner

Qwen (qwen/rpm-packaging).

## Next action

Nothing pending on the Qwen side. Optional cleanup: delete superseded
releases v0.1.0 and rpm-0.1.0-6e13e7e-1.fc45 (now publicly visible).

## Important constraints

- Forge owns /home/reason/Projects/ForgeProjects/hyprsm-rpm.
- Qwen owns /home/reason/Projects/QwenProjects/hyprsm-rpm.
- KatCoder owns /home/reason/Projects/KatCoderProjects/hyprsm-rpm.
- ChatGPT owns /home/reason/Projects/ChatGPTProjects/hyprsm-rpm.
- Exchange committed work through handoff.
- Mirror every meaningful checkpoint to the GitHub remote named github.
- A complete checkpoint requires local HEAD, handoff, and github to have the same full SHA.
- Preserve meaningful work with commits/checkpoints before switching agents.
