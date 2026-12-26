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
- Pending at handoff: merge to main triggers CI publish of
  rpm-0.1.0-20261219.1.fc45; then verify published RPM requires and local
  mirror consumption (hyprsm-sync.sh).
- Out of scope here: installing/upgrading on Reason's machine (his step).

One potential next action: if CI fails, inspect the run log under
.github/workflows/hyprsm-rpm.yml (fingerprint step is the new failure
point) and repair the observed error only.
