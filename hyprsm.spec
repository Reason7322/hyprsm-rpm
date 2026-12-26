# Spec for hyprsm, packaged from a pinned upstream commit tarball.
# Upstream has no tags/releases; source is vendored under sources/.
%global commit 6e13e7e1e1481e2ec6657d4ae67435387e1ac635
%global shortcommit 6e13e7e
%global commitdate 2026-12-19

Name:           hyprsm
Version:        0.1.0
Release:        1%{?dist}
Summary:        System monitor for Wayland compositors

License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprsm
# GitHub per-commit archive for the pinned sha (no upstream tags exist).
Source0:        %{name}-%{version}-%{shortcommit}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconf-pkg-config
BuildRequires:  pkgconfig(hyprtoolkit) >= 0.8.0
BuildRequires:  pkgconfig(hyprutils) >= 0.14.4
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(xkbcommon)

%description
hyprsm is a system monitor for Wayland compositors, written in Hyprtoolkit.
It lists apps and background processes grouped by systemd unit, and shows
CPU, memory, swap, GPU, disk, network, battery and sensor utilization with
history graphs.

%prep
%setup -q -n %{name}-%{commit}

%build
# Upstream tests need GTest and are disabled in Release builds by default.
%cmake -DHYPRSM_COMMIT=%{shortcommit} -DHYPRSM_COMMIT_DATE=%{commitdate}
%cmake_build

%install
%cmake_install

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop

%changelog
* Sat Dec 26 2026 Qwen <qwen@local> - 0.1.0-20261226
- Rebuilt against hyprtoolkit 0.9.0 (libhyprtoolkit.so.9) from the
  lionheartp/Hyprland COPR; CI now records dependency fingerprints and
  rebuilds an existing commit's release when they change.
* Sat Dec 19 2026 Qwen <qwen@local> - 0.1.0-1
- Initial RPM package of hyprsm 0.1.0, pinned to upstream commit 6e13e7e.
