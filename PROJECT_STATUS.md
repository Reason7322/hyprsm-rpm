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
  to private release tagged rpm-<version>-<shortsha>-1.fc45). Triggers:
  daily schedule, workflow_dispatch, push to main, PR validation. NOT yet
  test-run; schedule requires the workflow on default branch (main).

## Current owner

Qwen (qwen/rpm-packaging).

## Next action

Test the workflow via workflow_dispatch on this branch; then Reason decides
whether to merge qwen/rpm-packaging to main so the daily schedule activates.

## Important constraints

- Forge owns /home/reason/Projects/ForgeProjects/hyprsm-rpm.
- Qwen owns /home/reason/Projects/QwenProjects/hyprsm-rpm.
- KatCoder owns /home/reason/Projects/KatCoderProjects/hyprsm-rpm.
- ChatGPT owns /home/reason/Projects/ChatGPTProjects/hyprsm-rpm.
- Exchange committed work through handoff.
- Mirror every meaningful checkpoint to the GitHub remote named github.
- A complete checkpoint requires local HEAD, handoff, and github to have the same full SHA.
- Preserve meaningful work with commits/checkpoints before switching agents.
