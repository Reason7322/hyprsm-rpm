# Qwen -> Forge Handoff

## 2026-12-26 (Qwen) - hyprtoolkit 0.9 ABI repair

Goal (authorized by Reason): make the hyprsm RPM automation detect
dependency ABI changes instead of skipping rebuilds, and republish a RPM
compatible with the current Fedora 45 COPR (hyprtoolkit 0.9.0 /
libhyprtoolkit.so.9).

State: implemented and locally tested on branch qwen/rpm-packaging.

- Verified upstream commit unchanged (6e13e7e, 2026-12-19); COPR now
  resolves hyprtoolkit-devel 0.9.0-1.fc45 + hyprutils-devel 0.14.5-1.fc45.
- Container test build (fedora:45 + COPR): hyprsm 0.1.0 compiles unmodified
  against hyprtoolkit 0.9.0; RPM requires libhyprtoolkit.so.9; `--help`
  smoke test exit 0. No source patch was needed.
- Workflow now fingerprints hyprtoolkit/hyprutils devel versions, records
  them in release bodies, and rebuilds an existing commit-date release with
  a `.N` suffix when they change (legacy releases rebuild once). Sync
  script accepts `.N` tags. Logic exercised with mocked gh/dnf across five
  scenarios; all passed. Details in PROJECT_STATUS.md.
- Done after handoff: PR #8/#9 merged; CI published
  rpm-0.1.0-20261219.1.fc45 (requires libhyprtoolkit.so.9). First CI attempt
  failed at the new Inspect step because rpmbuild cleans BUILDROOT contents;
  fixed by extracting the binary from the RPM (rpm2cpio) for the smoke test.
  Also fixed a dnf5 repoquery newline quirk that concatenated fingerprints;
  comparison is now whitespace-normalized so the first fingerprinted release
  matches future ones without a spurious rebuild. Local mirror verified:
  hyprsm-sync.sh mirrored the .1 release; dnf sees it; installed packages
  untouched. Details and evidence in PROJECT_STATUS.md.
- Second fix after that: fingerprint lookup now reads the NEWEST
  commit-date release (base or highest .N), because the legacy base release
  never records one (the first such lookup published a duplicate .2).
  Mock-tested across five states; PROJECT_STATUS.md has the incident note.
  Real-CI confirmation: post-fix run skipped with "already published as
  rpm-0.1.0-20261219.2.fc45 with unchanged dependencies"; no .3 created.
- Out of scope here: installing/upgrading on Reason's machine (his step).

One potential next action: none on the Qwen side; awaiting Reason's decision
on the local upgrade.
