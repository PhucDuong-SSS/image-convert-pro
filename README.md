# Image Convert Pro v1.1.1

Công cụ desktop và CLI chuyển đổi, resize, nén, đổi tên ảnh hàng loạt. Python + PySide6 + Pillow. Xử lý offline, không gửi ảnh lên mạng.

### Thay đổi v1.1.1

Linux: sử dụng GLib/GIO của hệ điều hành để tránh xung đột GTK trên Ubuntu 24.04. CI kiểm tra bộ cài trên Ubuntu 22.04 và 24.04.

## 1. Cài đặt từ GitHub Releases

Mở repository → Releases → v1.1.1 → Assets. Repo private yêu cầu tài khoản được cấp quyền. Các file sau sẽ xuất hiện khi workflow Release chạy thành công:

| Hệ điều hành | File |
|---|---|
| Ubuntu x64 | `image-convert-pro_1.1.1_linux_amd64.deb` |
| Windows x64 | `image-convert-pro_1.1.1_windows_x64_setup.exe` hoặc `image-convert-pro_1.1.1_windows_x64_portable.zip` |
| macOS Apple Silicon | `image-convert-pro_1.1.1_macos_arm64.dmg` |
| macOS Intel | `image-convert-pro_1.1.1_macos_x86_64.dmg` |
| macOS CLI | ZIP có hậu tố `_cli.zip`, chọn đúng kiến trúc |

### Ubuntu

```bash
sudo apt install ./image-convert-pro_1.1.1_linux_amd64.deb
image-convert-pro
```

Ứng dụng xuất hiện trong Applications. Python/Qt được đóng gói; apt có thể cần tải thư viện hệ thống. Gỡ bằng `sudo apt remove image-convert-pro`.

### Windows

Chạy installer, mở ứng dụng từ Start Menu. Bản portable: giải nén toàn bộ ZIP, mở `gui/ImageConvertPro.exe`. CLI nằm trong `cli/image-convert-pro.exe` (không tự thêm PATH). Với installer mặc định, chạy PowerShell:

```powershell
& "$env:LOCALAPPDATA/Programs/ImageConvertPro/cli/image-convert-pro.exe" --help
```

Nếu cài thư mục khác, sửa đường dẫn. Bản chưa ký có thể bị SmartScreen cảnh báo; xác minh nguồn và checksum trước khi chạy. Gỡ qua Settings → Apps.

### macOS

Kiểm tra kiến trúc bằng `uname -m`. Mở DMG và kéo ứng dụng vào Applications. CLI: giải nén ZIP riêng và chạy `./image-convert-pro/image-convert-pro --help` từ thư mục chứa bundle. Giữ nguyên toàn bộ thư mục CLI. Bản chưa có Developer ID/notarization có thể bị Gatekeeper chặn; chỉ mở theo chính sách bảo mật của công ty sau khi xác minh nguồn. Không tắt Gatekeeper toàn hệ thống.

### Kiểm tra checksum

Linux: `sha256sum -c SHA256SUMS.txt --ignore-missing`. macOS: `shasum -a 256 TEN_FILE`. Windows: `Get-FileHash TEN_FILE -Algorithm SHA256`. So sánh với SHA256SUMS.txt trong cùng Release.

## 2. Sử dụng GUI

1. Add files / Add folder hoặc kéo thả ảnh. Chọn ảnh để xem preview.
2. Chọn format WebP, JPG, PNG, BMP hoặc TIFF.
3. Chọn Width/Height (0 = tự động), chế độ Fit/Crop/Pad/Stretch.
4. Chọn Quality (1–100), Max KB (0 = không giới hạn), Workers (1–16).
5. Nhập Rename prefix nếu muốn đổi tên, chọn thư mục output.
6. Convert all; theo dõi tiến độ và thống kê. File lỗi không ghi đè ảnh gốc.

Fit giữ tỷ lệ và nằm trong khung; Crop cắt giữa để lấp đầy; Pad thêm lề trong suốt (trắng với JPG/BMP); Stretch kéo giãn. Crop/Pad/Stretch cần cả hai chiều. Quality chỉ ảnh hưởng JPG/WebP. Max KB là giới hạn cứng; không đạt thì báo lỗi. Ảnh động/đa trang chỉ lấy frame đầu, không giữ metadata. Thư mục không quét đệ quy. File đích trùng tên được thêm hậu tố. Filesystem cần hỗ trợ hard link (NTFS, APFS, ext4; FAT/exFAT không hỗ trợ).

## 3. CLI

```bash
image-convert-pro ./input -o ./output --format webp --width 1080 --height 1920 --mode fit --quality 85 --max-kb 200 --prefix anime --workers 4 --csv report.csv
```

| Tham số | Ý nghĩa |
|---|---|
| `paths` | Một hoặc nhiều file/thư mục |
| `-o`, `--output` | Thư mục đích, bắt buộc khi dùng CLI |
| `--format` | webp, jpg, png, bmp, tiff |
| `--width`, `--height` | Pixel, 0 = tự động |
| `--mode` | fit, crop, pad, stretch |
| `--quality` | 1–100 |
| `--max-kb` | Giới hạn KB |
| `--prefix` | Ví dụ anime → anime-001.webp |
| `--workers` | 1–16 |
| `--csv` | Báo cáo CSV mới, không ghi đè |
| `--version` | Phiên bản |

Exit 0 thành công, 1 có ảnh lỗi, 2 cấu hình không hợp lệ. Không truyền paths sẽ mở GUI. Trên Windows/macOS dùng đường dẫn executable như mục 1 hoặc thay bằng `python -m image_convert` khi chạy source.

## 4. Developer: chạy source

Cần Python 3.11. Ubuntu: `sudo apt install python3-venv libegl1 libgl1 libxcb-cursor0 libxkbcommon-x11-0` (cài Python 3.11 nếu chưa có).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m image_convert
python -m unittest discover -s tests -v
```

Windows PowerShell: `py -3.11 -m venv .venv`, sau đó dùng `.venv\Scripts\python.exe -m pip install -r requirements.txt` và `.venv\Scripts\python.exe -m image_convert`. Không cần thay đổi execution policy để chạy source. Cài dependency ban đầu cần Internet hoặc wheelhouse tương thích.

## 5. Build thủ công

Cài `python -m pip install -r requirements-build.txt` trong venv đã cài runtime. Build trên đúng OS/CPU; không cross-compile.

- Ubuntu: `bash scripts/build-deb.sh` (cần dpkg-deb).
- Windows: cài Inno Setup 6, chạy `./scripts/build-windows.ps1` trong PowerShell đã kích hoạt venv.
- macOS: `bash scripts/build-macos.sh`.

File phát hành nằm trong `release/`. Không commit thư mục build/dist/release.

## 6. GitHub Actions và Release

CI chạy khi push branch hoặc PR; test core, CLI và smoke test GUI offscreen trên bốn runner. Release chạy khi push tag `v*`, kiểm tra version, build từng nền tảng, tổng hợp checksum và publish khi mọi build thành công. Repo phải bật Actions và cho phép workflow publish release (`contents: write`). Runner macOS Intel/ARM cần khả dụng với tài khoản/organization; private repo có thể phát sinh phí CI.

Ví dụ phát hành lần đầu sau khi áp dụng bản nâng cấp:

```bash
git add .
git commit -m 'feat: cross-platform v1.1.1'
git push origin main
git tag -a v1.1.1 -m 'Cross-platform release'
git push origin v1.1.1
```

Vào Actions → Release để xem tiến độ. Sau khi xanh, mở Releases hoặc chạy `gh release view v1.1.1`. Tải từ thư mục repo bằng `gh release download v1.1.1 --pattern '*.deb'`. Nếu đứng ngoài repo, thêm `--repo TEN_OWNER/image-convert-pro` với owner thật.

Phiên bản tiếp theo: cập nhật VERSION và `image_convert/__init__.py` cùng giá trị, chạy test, commit, push, tạo tag mới. Workflow từ chối tag/version không khớp. Nếu build lỗi, đọc log, sửa code và dùng tag phiên bản mới; không ghi đè release đã phát hành. Nếu lỗi hạ tầng tạm thời, rerun failed jobs.

## 7. Chia sẻ nội bộ

Repo Settings → Collaborators and teams → cấp quyền. Người chỉ sử dụng app cần quyền đọc repo private. Developer tạo feature branch và PR vào main. Khuyến nghị bật branch protection nếu gói GitHub hỗ trợ.

## 8. Giới hạn kiểm thử

Bản nâng cấp giữ core cũ, thêm kiểm thử CLI đường dẫn Unicode. Build native, GUI và installer cần được xác nhận bằng GitHub Actions và máy thật. Chưa tích hợp chữ ký Windows/Apple, auto-update hoặc hỗ trợ Linux ARM/Windows ARM. Linux build baseline Ubuntu 22.04; cần kiểm tra cài trên 24.04. Không bảo đảm tương thích mọi bản OS cũ.
