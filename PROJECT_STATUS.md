# hyprsm-rpm - Project Status

## Current milestone

RPM packaging of hyprsm 0.1.0 plus update automation (branch qwen/rpm-packaging).
Active work (2026-12-26): repair update automation for the hyprtoolkit 0.9
ABI change and republish a compatible RPM (mission authorized by Reason).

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

## 2026-12-26: hyprtoolkit 0.9 ABI repair (complete)

- Problem: Fedora 45 COPR lionheartp/Hyprland now ships hyprtoolkit 0.9.0
  (libhyprtoolkit.so.9); the only published release rpm-0.1.0-20261219.fc45
  requires libhyprtoolkit.so.8. The workflow skipped rebuilds whenever the
  commit-date release tag existed, so dependency bumps were silently ignored.
- Evidence gathered: latest upstream commit is still 6e13e7e (2026-12-19);
  COPR resolves hyprtoolkit-devel 0.9.0-1.fc45 and hyprutils-devel
  0.14.5-1.fc45 (repoquery in a fedora:45 container).
- Local CI-equivalent container build (podman fedora:45 + COPR, 2026-12-26):
  hyprsm 0.1.0 compiles unmodified against hyprtoolkit 0.9.0 (no source
  patch needed); produced hyprsm-0.1.0-20261226.fc45.x86_64.rpm requiring
  libhyprtoolkit.so.9()(64bit) and libhyprutils.so.13()(64bit); `hyprsm
  --help` exited 0 (verified via rpm2cpio extraction); no unpackaged-file
  warnings.
- Workflow fix (.github/workflows/hyprsm-rpm.yml): the upstream step now
  fingerprints the resolved hyprtoolkit-devel/hyprutils-devel versions,
  records the fingerprint in each release body, and skips an existing
  commit-date release only when its recorded fingerprint matches. Otherwise
  it rebuilds with a `.N`-suffixed release (rpm-<ver>-<date>.<N>.fc45,
  Release <date>.<N>%{?dist}). Releases published before fingerprinting
  record nothing and are rebuilt once. Fingerprint comparison is
  whitespace-normalized so the concatenated form recorded by the first
  fingerprinted release still matches (no spurious extra rebuild).
  Inspect step asserts the RPM requires a libhyprtoolkit soname and
  smoke-tests `hyprsm --help` from a rpm2cpio extraction (rpmbuild cleans
  BUILDROOT contents after packaging, so a BUILDROOT find comes up empty -
  this caused the first CI attempt to fail at Inspect; fixed in 7488f1c).
- hyprsm-sync.sh tag regex accepts the optional `.N` suffix; parsing and
  NVR check verified against both tag shapes. Decision logic exercised with
  mocked gh/dnf for: missing tag (build base), matching fingerprint (skip),
  concatenated legacy fingerprint matching current (skip), legacy release
  without fingerprint (rebuild .1), changed fingerprint (rebuild .1), and
  existing .1/.2 with changed deps (rebuild .3). All passed.
- Spec: BuildRequires floors unchanged (>= 0.8.0 satisfied by 0.9.0);
  changelog entry added. Vendored baseline tarball/spec pin unchanged
  (upstream commit unchanged).
- dnf5 quirk found: `dnf repoquery --qf` omits the trailing newline, so a
  multi-spec query concatenates results onto one line (this is why the
  published .1 release body records the fingerprint without a space). The
  fingerprint is now built per package with explicit joins.
- PUBLISHED: rpm-0.1.0-20261219.1.fc45 (CI run 51996953236, PR #9 merge).
  NVR hyprsm-0.1.0-20261219.1.fc45; requires libhyprtoolkit.so.9()(64bit)
  and libhyprutils.so.13()(64bit); body records fingerprint
  hyprtoolkit-devel-0.9.0-1.fc45 + hyprutils-devel-0.14.5-1.fc45.
- Incident: the first fingerprinted run compared only the BASE tag's body
  for the recorded fingerprint. The legacy base release has none, so the
  post-merge run rebuilt and published rpm-0.1.0-20261219.2.fc45
  (duplicate of .1: same commit/deps). Fixed: the workflow now looks up the
  NEWEST existing release for the commit-date (gh release list + sort -V)
  and reads its fingerprint. Mock-tested: real state (base legacy + .1/.2
  recorded) skips; concatenated record skips; legacy-only rebuilds .1;
  changed deps rebuild .2; base-recorded future state skips. .2 remains
  published (deleting it is Reason's call); the mirror syncs .2 as latest.
  Confirmed in real CI: run 51999432572 skipped with "already published
  as rpm-0.1.0-20261219.2.fc45 with unchanged dependencies"; no .3 created.
- Local mirror verified (2026-12-26): hyprsm-sync.sh mirrored the .1
  and .2 releases (sha256 OK, NVR check OK, createrepo updated); dnf
  repoquery shows hyprsm-0.1.0-20261219.2.fc45 available via
  hyprsm-private (highest NVR). The installed package was NOT touched:
  still hyprsm-0.1.0-20261219.fc45 with hyprtoolkit 0.8.0-2.fc45 /
  hyprutils 0.14.5-1.fc45 installed (consistent: installed hyprsm requires
  .so.8, satisfied by installed hyprtoolkit 0.8).
- Reason's upgrade path (his step, not performed here): `sudo dnf upgrade`
  should pull hyprsm-0.1.0-20261219.2.fc45 and hyprtoolkit 0.9.0 together;
  GUI runtime verification remains separate.

## Current owner

Qwen (qwen/rpm-packaging).

## Next action

Nothing pending on the Qwen side. Reason's decision: upgrade on M A C H I N E
(see above). Optional cleanup (Reason's call): delete the superseded
rpm-0.1.0-20261219.fc45 release.

## Important constraints

- Forge owns /home/reason/Projects/ForgeProjects/hyprsm-rpm.
- Qwen owns /home/reason/Projects/QwenProjects/hyprsm-rpm.
- KatCoder owns /home/reason/Projects/KatCoderProjects/hyprsm-rpm.
- ChatGPT owns /home/reason/Projects/ChatGPTProjects/hyprsm-rpm.
- Exchange committed work through handoff.
- Mirror every meaningful checkpoint to the GitHub remote named github.
- A complete checkpoint requires local HEAD, handoff, and github to have the same full SHA.
- Preserve meaningful work with commits/checkpoints before switching agents.
