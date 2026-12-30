#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$(mktemp -d); trap 'rm -rf "$root"' EXIT
mkdir -p "$root/DEBIAN" "$root/usr/lib/image-convert-pro" "$root/usr/bin" "$root/usr/share/applications"
cp -r image_convert "$root/usr/lib/image-convert-pro/"
find "$root" -name __pycache__ -type d -exec rm -rf {} +
cat > "$root/DEBIAN/control" <<'EOF'
Package: image-convert-pro
Version: 1.0.0
Architecture: all
Maintainer: Image Convert Pro contributors
Depends: python3, python3-pil, python3-pyside6.qtwidgets
Section: graphics
Priority: optional
Description: Offline GUI and CLI batch image converter
EOF
cat > "$root/usr/bin/image-convert-pro" <<'EOF'
#!/bin/sh
export PYTHONPATH=/usr/lib/image-convert-pro${PYTHONPATH:+:$PYTHONPATH}
exec /usr/bin/python3 -m image_convert "$@"
EOF
chmod 755 "$root/usr/bin/image-convert-pro"
cat > "$root/usr/share/applications/image-convert-pro.desktop" <<'EOF'
[Desktop Entry]
Name=Image Convert Pro
Exec=image-convert-pro
Icon=image-x-generic
Type=Application
Categories=Graphics;Utility;
Terminal=false
EOF
mkdir -p dist
dpkg-deb --root-owner-group --build "$root" dist/image-convert-pro_1.0.0_all.deb
