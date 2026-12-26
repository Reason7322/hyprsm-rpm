# hyprsm RPM — Fedora 45 (x86_64)

Unofficial, personal-use Fedora RPM packaging for **[hyprsm](https://github.com/hyprwm/hyprsm)**, a system monitor for Wayland compositors written in Hyprtoolkit.

**Original project:** [hyprwm/hyprsm](https://github.com/hyprwm/hyprsm). hyprsm's source code, documentation, and application bug reports are maintained upstream. **This RPM repository is not affiliated with or maintained by the hyprsm developers.**

> ### This packaging has been 100% vibe coded by Qwen (Local LLM). Use it at your own discretion.

## Install on Fedora 45

**Requirements:** Fedora 45, x86_64. **No GitHub account or authentication is required.**

1. Open the **[latest RPM release](https://github.com/Reason7322/hyprsm-rpm/releases/latest)**.
2. Under **Assets**, download the main `hyprsm-<version>-<YYYYMMDD>.fc45.x86_64.rpm` file (not the checksum file). For example, for version 0.1.0-20261219:

   ```bash
   sudo dnf install "$HOME/Downloads/hyprsm-0.1.0-20261219.fc45.x86_64.rpm"
   ```

   Replace the filename if the published version is newer.

3. Verify and launch:

   ```bash
   rpm -q hyprsm
   hyprsm
   ```

**A one-time RPM installation does not set up automatic repository synchronization.** To make newer versions available in normal `sudo dnf upgrade` runs, use the optional instructions below.

## Optional: configure DNF updates

This repository publishes RPMs through **public GitHub Releases**, but it does **not** host a directly usable DNF repository. The included script creates a small local DNF mirror and can refresh it daily. It downloads through HTTPS and does not require a GitHub account.

### 1. Prepare the local mirror

```bash
sudo dnf install git curl jq createrepo_c

mkdir -p "$HOME/Projects"
git clone https://github.com/Reason7322/hyprsm-rpm.git "$HOME/Projects/hyprsm-rpm"

bash "$HOME/Projects/hyprsm-rpm/hyprsm-sync.sh"
```

The download is verified against the release's SHA-256 checksum before it is added to `~/.local/share/hyprsm-rpm-repo`.

### 2. Register the local repository with DNF

The `.repo.example` template contains an `@HOME@` placeholder. The following command replaces it with your actual home-directory path:

```bash
sed "s|@HOME@|$HOME|g" "$HOME/Projects/hyprsm-rpm/hyprsm-private.repo.example" \
  | sudo tee /etc/yum.repos.d/hyprsm-private.repo >/dev/null

sudo dnf makecache --refresh
dnf repoquery --available --repo hyprsm-private hyprsm
```

You should see the latest mirrored `hyprsm` RPM listed as an available package.

### 3. Enable daily synchronization (optional)

The systemd service template contains an `@SYNC_SCRIPT@` placeholder. Substitute your own script location and install it alongside the timer:

```bash
mkdir -p "$HOME/.config/systemd/user"

sed "s|@SYNC_SCRIPT@|$HOME/Projects/hyprsm-rpm/hyprsm-sync.sh|g" \
  "$HOME/Projects/hyprsm-rpm/hyprsm-private-sync.service.example" \
  > "$HOME/.config/systemd/user/hyprsm-private-sync.service"

install -m 644 "$HOME/Projects/hyprsm-rpm/hyprsm-private-sync.timer.example" \
  "$HOME/.config/systemd/user/hyprsm-private-sync.timer"

systemctl --user daemon-reload
systemctl --user start hyprsm-private-sync.service
journalctl --user -u hyprsm-private-sync.service -n 30 --no-pager

# Enable only after verifying the sync service succeeds:
systemctl --user enable --now hyprsm-private-sync.timer
systemctl --user list-timers hyprsm-private-sync.timer
```

The timer runs the local sync **once daily**. The local Git checkout itself does not auto-update; if the packaging scripts change in this repository, run `git -C "$HOME/Projects/hyprsm-rpm" pull --ff-only` to receive those script updates.

Once a new RPM has synchronized, your normal command installs it:

```bash
sudo dnf upgrade
```

**The timer does not automatically install new software.** It only refreshes what DNF can see.

## What the packaging does

- Tracks the **newest upstream `main` commit**; hyprsm has no release tags to chase.
- Stamps the RPM release number with the **upstream commit date** (`YYYYMMDD`), so every published build has a strictly newer NVR and DNF can upgrade it. At most one release per upstream version per day.
- Records the **hyprtoolkit/hyprutils dependency versions** used for each build. If the COPR bumps either, the workflow rebuilds the same commit-date with a `.N`-suffixed release instead of silently skipping it.
- Builds **Fedora 45 x86_64** RPMs in a GitHub Actions container. `hyprtoolkit-devel` comes from the public `lionheartp/Hyprland` COPR — it is not in official Fedora repositories.
- Publishes successful builds as **public GitHub releases** with a SHA-256 sidecar, after package-content checks, and skips commits that are already published with unchanged dependencies.
- Supplies a local mirroring script plus DNF and systemd templates so normal Fedora upgrades can install newer packages.

## How releases are produced

1. GitHub Actions checks the newest upstream hyprsm commit daily (05:47 UTC), on demand via `workflow_dispatch`, and on pushes/PRs to this repository.
2. It downloads the exact commit tarball and pins the spec to the commit, its date, and the version from upstream's `VERSION` file. If a release for that commit-date already exists, it is reused only when its recorded `hyprtoolkit`/`hyprutils` dependency fingerprint matches the current one; otherwise the workflow rebuilds with a `.N`-suffixed release (e.g. `rpm-0.1.0-20261219.fc45.1`).
3. A Fedora 45 container compiles the RPM against the hyprtoolkit/hyprutils/libdrm/pixman/xkbcommon development packages.
4. Once the build and package-content checks pass, the RPM and its SHA-256 checksum are published as a private release, for example `rpm-0.1.0-20261219.fc45`.
5. Computers using the optional local mirror fetch the latest published RPM and make it visible to DNF.

## Files

| File | Purpose |
| --- | --- |
| `hyprsm.spec` | Fedora RPM recipe (baseline pin; CI rewrites version/commit/release per build) |
| `build.sh` | Local manual build using the vendored source tarball |
| `sources/` | Vendored upstream commit tarball (build baseline) |
| `.github/workflows/hyprsm-rpm.yml` | Upstream commit check, RPM build, and release publishing |
| `hyprsm-sync.sh` | Public release download, checksum verification, and local DNF mirror refresh |
| `hyprsm-private.repo.example` | Local DNF repository template |
| `hyprsm-private-sync.service.example` | systemd user service template |
| `hyprsm-private-sync.timer.example` | Daily synchronization timer template |

## Limitations and security

- **Unofficial, community-available packaging.** This is not an official Fedora RPM, COPR, or upstream hyprsm distribution.
- Currently built for **Fedora 45 x86_64 only**; other Fedora versions need separate builds and testing.
- The local DNF repo uses **`gpgcheck=0`**. RPMs are **not GPG-signed**. The sync script checks the package against a SHA-256 checksum published alongside it, but this does **not** provide independent publisher authentication. Use at your own discretion.
- `hyprtoolkit-devel` comes from a **third-party COPR** (`lionheartp/Hyprland`), not official Fedora repositories; changes there can break builds.
- At most one build per upstream version per day (date-based release numbers); multiple upstream commits on the same day share a single build. Dependency (hyprtoolkit/hyprutils) bumps add one `.N`-suffixed rebuild for the affected commit-date.
- New upstream commits may introduce build failures or runtime regressions. A successful automated build is not proof that all application features were tested (0.1.0 was manually installed and launched by the owner; later builds have only automated checks).

## Upstream project

Visit **[hyprsm by hyprwm](https://github.com/hyprwm/hyprsm)** for the original application, upstream documentation, and support.
