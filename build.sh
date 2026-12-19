#!/bin/sh
# Build the hyprsm RPM from the vendored source tarball using a
# repository-local rpmbuild topdir (build-rpm/, git-ignored).
set -eu
cd "$(dirname "$0")"

TOPDIR="$PWD/build-rpm"
mkdir -p "$TOPDIR/BUILD" "$TOPDIR/RPMS" "$TOPDIR/SOURCES" "$TOPDIR/SPECS" "$TOPDIR/SRPMS" "$TOPDIR/tmp"
cp -f hyprsm.spec "$TOPDIR/SPECS/"
cp -f sources/hyprsm-0.1.0-6e13e7e.tar.gz "$TOPDIR/SOURCES/"

# Keep rpm scratch inside the repo: /var/tmp may be read-only in sandboxes.
TMPDIR="$TOPDIR/tmp" rpmbuild --define "_topdir $TOPDIR" --define "_tmppath $TOPDIR/tmp" -ba "$TOPDIR/SPECS/hyprsm.spec"

echo "RPM:"
find "$TOPDIR/RPMS" -name '*.rpm'
