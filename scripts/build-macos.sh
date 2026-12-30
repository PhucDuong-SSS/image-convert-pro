#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(cat VERSION); arch=$(uname -m)
python -m PyInstaller --noconfirm --clean --onedir --windowed --name 'Image Convert Pro' --osx-bundle-identifier com.imageconvertpro.desktop gui_launcher.py
python -m PyInstaller --noconfirm --onedir --name image-convert-pro launcher.py
mkdir -p release
stage=$(mktemp -d); trap 'rm -rf "$stage"' EXIT
ditto 'dist/Image Convert Pro.app' "$stage/Image Convert Pro.app"
ln -s /Applications "$stage/Applications"
hdiutil create -volname 'Image Convert Pro' -srcfolder "$stage" -format UDZO -ov "release/image-convert-pro_${version}_macos_${arch}.dmg"
ditto -c -k --keepParent dist/image-convert-pro "release/image-convert-pro_${version}_macos_${arch}_cli.zip"
