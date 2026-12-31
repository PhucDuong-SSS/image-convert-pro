#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(cat VERSION)
python -m PyInstaller --noconfirm --clean --onedir --name image-convert-pro launcher.py
root=$(mktemp -d); trap 'rm -rf "$root"' EXIT
mkdir -p "$root/DEBIAN" "$root/opt" "$root/usr/bin" "$root/usr/share/applications" release
cp -a dist/image-convert-pro "$root/opt/"
# Use the host GLib family together with host GTK/GIO modules.
for lib in gio glib gmodule gobject gthread; do
    rm -f "$root/opt/image-convert-pro/_internal/lib${lib}-2.0.so.0"
done
arch=$(dpkg --print-architecture)
cat > "$root/DEBIAN/control" <<CONTROL
Package: image-convert-pro
Version: $version
Architecture: $arch
Maintainer: Image Convert Pro contributors
Depends: libc6, libglib2.0-0t64 | libglib2.0-0, libgl1, libegl1, libdbus-1-3, libxkbcommon-x11-0, libxcb-cursor0, libxcb-icccm4, libxcb-image0, libxcb-keysyms1, libxcb-render-util0, libxcb-xinerama0, libxcb-randr0, libxcb-shape0, libxcb-xfixes0, libxcb-sync1, libxcb-xkb1, libfontconfig1
Section: graphics
Priority: optional
Description: Offline GUI and CLI batch image converter
CONTROL
ln -s /opt/image-convert-pro/image-convert-pro "$root/usr/bin/image-convert-pro"
cat > "$root/usr/share/applications/image-convert-pro.desktop" <<'DESKTOP'
[Desktop Entry]
Name=Image Convert Pro
Exec=image-convert-pro
Icon=image-x-generic
Type=Application
Categories=Graphics;Utility;
Terminal=false
DESKTOP
dpkg-deb --root-owner-group --build "$root" "release/image-convert-pro_${version}_linux_${arch}.deb"
