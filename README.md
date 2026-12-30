# Image Convert Pro
Offline Python/PySide6 GUI and CLI for Linux. No network calls at runtime.

## Install from source (Ubuntu)
```
sudo apt install python3-venv libegl1 libgl1 libxcb-cursor0
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m image_convert
```
Initial dependency installation requires internet or a local wheelhouse. For offline installation use `pip install --no-index --find-links /path/to/wheels -r requirements.txt` with compatible wheels.

## Debian package
`sudo apt install ./image-convert-pro_1.0.0_all.deb`
The package uses system Python, Pillow and `python3-pyside6.qtwidgets`. Check availability with `apt-cache policy python3-pyside6.qtwidgets`. Not all Ubuntu releases provide it; use the source/venv method in that case. This is a dependency-based package, not a bundled offline installer. Launch from Applications or `image-convert-pro`.

## CLI
```
image-convert-pro ~/Pictures/input -o ~/Pictures/output --format webp --width 1080 --height 1920 --mode fit --quality 85 --max-kb 200 --prefix anime --workers 4 --csv report.csv
```
From source replace `image-convert-pro` with `python -m image_convert`.
Fit preserves aspect ratio; crop fills and crops centrally; pad adds transparent margins (white for JPEG/BMP); stretch changes aspect ratio. Zero width/height means automatic. Max KB is a hard limit; if compression cannot reach it, the file fails without output. Quality affects JPEG/WebP only. Animated/multipage images use the first frame. Metadata is not retained. Folder selection is nonrecursive. Existing files and originals are never overwritten. CSV is CLI only and must not already exist. Exit status 1 means some conversions failed, 2 means invalid batch settings.

## Build and test
```
python -m unittest discover -s tests -v
bash scripts/build-deb.sh
```
Core tests passed in the build environment; GUI and installation on actual Ubuntu were not tested because Qt dependencies were unavailable. Package is architecture-independent source, with external native dependencies.
