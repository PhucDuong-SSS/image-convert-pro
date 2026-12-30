# Image Convert Pro

Ứng dụng chuyển đổi, resize, nén và đổi tên ảnh hàng loạt trên Linux/Ubuntu. Viết bằng Python, PySide6 và Pillow; hỗ trợ giao diện desktop (GUI) và dòng lệnh (CLI). Toàn bộ xử lý ảnh diễn ra trên máy, không gọi API hay upload ảnh.

## 1. Tính năng

- Chọn nhiều ảnh, thư mục hoặc kéo thả; xem trước ảnh gốc.
- Đọc PNG, JPG/JPEG, WebP, BMP, TIFF; xuất WebP, JPG, PNG, BMP, TIFF.
- Resize theo chiều rộng, chiều cao; hỗ trợ Fit, Crop, Pad, Stretch.
- Nén JPEG/WebP theo quality và giới hạn dung lượng KB.
- Đổi tên hàng loạt theo prefix, sắp xếp tên tự nhiên (1, 2, 10).
- Xử lý song song 1–16 worker, hiển thị tiến độ và thống kê dung lượng.
- Xuất báo cáo CSV qua CLI; không ghi đè ảnh gốc hoặc file đã tồn tại.

## 2. Cài đặt cho thành viên trong team

### Cách A — Cài từ GitHub Releases (khuyến nghị nếu đủ dependency)

Truy cập repository `image-convert-pro` → **Releases** → chọn phiên bản → tải file `image-convert-pro_1.0.0_all.deb` trong Assets. Với repo private, cần đăng nhập tài khoản đã được cấp quyền.

Hoặc tải bằng GitHub CLI:

```bash
sudo apt update
sudo apt install -y gh
gh auth login
# Thay TEN_OWNER bằng username hoặc organization thật trên GitHub.
gh release download v1.0.0 --repo TEN_OWNER/image-convert-pro --pattern '*.deb'
```

Nếu đang đứng trong thư mục repo đã clone, có thể bỏ `--repo`:

```bash
gh release download v1.0.0 --pattern '*.deb'
```

Kiểm tra dependency và cài đặt tại thư mục chứa file tải về:

```bash
apt-cache policy python3-pyside6.qtwidgets
sudo apt install ./image-convert-pro_1.0.0_all.deb
image-convert-pro
```

Có thể mở **Image Convert Pro** từ Applications của Ubuntu. Nếu Qt không có candidate trong apt, dùng cách B; không nên ép cài bằng cách bỏ qua dependency.

### Cách B — Chạy từ source (phù hợp cả developer)

```bash
sudo apt update
sudo apt install -y git python3 python3-venv libegl1 libgl1 libxcb-cursor0
# Thay TEN_OWNER bằng owner thật.
git clone https://github.com/TEN_OWNER/image-convert-pro.git
cd image-convert-pro
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m image_convert
```

Nếu đã tải ZIP, giải nén rồi `cd` vào thư mục chứa `requirements.txt`, bỏ qua bước clone. Yêu cầu thư viện: Pillow >= 10, PySide6 >= 6.6 (cần Python và wheel tương thích). Không dùng `sudo pip install`.

Mỗi lần mở terminal mới:

```bash
cd /duong-dan/image-convert-pro
source .venv/bin/activate
python -m image_convert
```

### Cài đặt offline

Ứng dụng không cần mạng khi chạy. Lần đầu cài thư viện cần Internet hoặc bộ wheel đã chuẩn bị trên máy có cùng nền tảng, kiến trúc và phiên bản Python:

```bash
# Máy có mạng
python -m pip download --only-binary=:all: -r requirements.txt -d wheels
# Máy offline, trong virtualenv, sau khi sao chép wheels
python -m pip install --no-index --find-links ./wheels -r requirements.txt
```

Các thư viện hệ thống Qt vẫn cần được cài sẵn. File `.deb` hiện tại không chứa sẵn Python/Qt/Pillow và không phải bộ cài offline độc lập.

## 3. Sử dụng GUI

1. Mở ứng dụng bằng `image-convert-pro` (hoặc `python -m image_convert` từ source).
2. Chọn **Add files**, **Add folder**, hoặc kéo thả file/thư mục. **Clear** xóa danh sách chọn, không xóa ảnh trên ổ đĩa.
3. Chọn một ảnh trong danh sách để xem preview.
4. Chọn Format, Resize mode và thông số bên dưới.
5. Chọn Output folder (mặc định `~/Pictures/converted`). Nên dùng thư mục khác input.
6. Bấm **Convert all**, đợi progress hoàn tất. Xem số ảnh thành công/thất bại và dung lượng trước/sau. Nếu lỗi, hộp thoại hiển thị tối đa 10 lỗi đầu.

| Trường | Ý nghĩa | Mặc định GUI |
|---|---|---|
| Format | Định dạng đầu ra | webp |
| Resize mode | fit / crop / stretch / pad | fit |
| Width / Height | Pixel, 0 = tự động với fit | 0 / 0 |
| Quality | 1–100, chỉ JPEG/WebP | 85 |
| Max KB | Giới hạn cứng, 0 = không giới hạn | 0 |
| Workers | Số luồng xử lý, 1–16 | 4 |
| Rename prefix | Tiền tố tên ảnh; bỏ trống giữ stem gốc | Trống |

Không đóng cửa sổ khi đang xử lý. Phiên bản hiện tại chưa hỗ trợ hủy batch, preview ảnh đầu ra hoặc xuất CSV từ GUI.

## 4. Các chế độ resize

| Mode | Cách xử lý | Ví dụ ảnh 1200×800 → khung 600×600 |
|---|---|---|
| fit | Giữ tỷ lệ, nằm trong khung | 600×400 |
| crop | Giữ tỷ lệ, cắt giữa ảnh cho đầy khung | 600×600 |
| pad | Giữ tỷ lệ, thêm lề trong suốt (trắng với JPG/BMP) | 600×600 |
| stretch | Ép đúng kích thước, có thể méo ảnh | 600×600 |

Fit cho phép nhập một chiều bằng 0 để tính tự động; cả hai bằng 0 giữ kích thước sau khi chỉnh hướng EXIF. Ba mode còn lại yêu cầu cả width và height lớn hơn 0. Có thể phóng to ảnh; không có tùy chọn chống upscale hiện tại.

## 5. Sử dụng CLI

Cú pháp:

```bash
image-convert-pro INPUT [INPUT ...] -o OUTPUT [OPTIONS]
image-convert-pro --help
```

Nếu chạy source, thay `image-convert-pro` bằng `python -m image_convert` trong mọi ví dụ. Không truyền input sẽ mở GUI.

| Tham số | Giá trị / mặc định |
|---|---|
| `INPUT` | Một hoặc nhiều file/thư mục |
| `-o`, `--output` | Thư mục đầu ra, bắt buộc |
| `--format` | webp (mặc định), jpg, png, bmp, tiff |
| `--width`, `--height` | 0–20000, mặc định 0 |
| `--mode` | fit (mặc định), crop, stretch, pad |
| `--quality` | 1–100, mặc định 85 |
| `--max-kb` | Số nguyên không âm, mặc định 0 |
| `--prefix` | Chữ, số, dấu gạch dưới hoặc gạch ngang |
| `--workers` | 1–16, mặc định 4 |
| `--csv` | Đường dẫn CSV mới, không được tồn tại |

### Convert cả thư mục sang WebP

```bash
image-convert-pro ~/Pictures/input -o ~/Pictures/output --format webp --quality 85
```

### Resize wallpaper đúng 1080×1920, tối đa 200 KB

```bash
image-convert-pro ~/Pictures/input -o ~/Pictures/wallpapers \
  --format webp --width 1080 --height 1920 --mode crop \
  --quality 90 --max-kb 200 --workers 4 --prefix anime
```

### Resize theo chiều rộng, giữ tỷ lệ

```bash
image-convert-pro ~/Pictures/input -o ~/Pictures/resized --width 800 --mode fit
```

### Đổi tên hàng loạt

```bash
image-convert-pro ~/Pictures/input -o ~/Pictures/renamed --format webp --prefix anime
```

Kết quả: `anime-001.webp`, `anime-002.webp`, `anime-003.webp`... theo thứ tự tự nhiên của đường dẫn nguồn. Nếu tên đã tồn tại, thêm hậu tố `-1`, `-2`... Không có chế độ chỉ đổi tên mà không encode lại ảnh.

### Chuyển nhiều nguồn và xuất báo cáo

```bash
image-convert-pro './input A' ./input-b ./sample.png -o ./output \
  --format webp --quality 85 --csv ./report.csv
```

CSV có các cột `source`, `output`, `before`, `after`, `error`. Dung lượng tính bằng byte; file thất bại có before/after bằng 0. Không dùng tên CSV đã tồn tại: CLI hiện tại có thể báo lỗi sau khi ảnh đã được xử lý. Thư mục cha của CSV phải tồn tại.

Exit code: 0 thành công, 1 có ảnh thất bại, 2 lỗi tham số hoặc batch được xử lý bởi CLI; lỗi I/O CSV chưa được xử lý riêng.

## 6. Preset gợi ý cho asset ứng dụng

Đây là thông số tham khảo, không phải preset tích hợp sẵn. Kiểm tra yêu cầu FE trước khi dùng.

| Asset | Width × Height | Mode | Format | Quality | Max KB |
|---|---|---|---|---|---|
| Lock wallpaper | 1080×1920 | crop | webp | 85 | 200 |
| Lock template | 360×800 | crop | webp | 90 | 150 |
| Tarot card | 600×1000 | fit | webp | 85 | 150 |
| Recipe | 800×800 | crop | webp | 85 | 150 |
| Sticker | 512×512 | fit | webp | 80 | 128 |

Giới hạn KB không bảo đảm mọi ảnh đều convert thành công. 1 KB trong ứng dụng = 1024 byte. Nếu JPEG/WebP vượt giới hạn, chương trình thử giảm quality từng bước 5 và cuối cùng thử quality 1. Không tự giảm kích thước; nếu vẫn vượt giới hạn, ảnh đó thất bại và không xuất file. Với PNG/BMP/TIFF không có vòng giảm quality.

## 7. Quy tắc và giới hạn

- Thư mục input chỉ quét một cấp, không quét thư mục con; đường dẫn trùng được loại bỏ.
- Không ghi đè file có sẵn, kể cả khi output trùng input. Nên tách input/output để tránh lần chạy sau đọc lại ảnh đã convert.
- Ảnh động và TIFF nhiều trang chỉ xử lý frame đầu tiên; metadata không được giữ lại.
- Ảnh trong suốt được giữ ở định dạng hỗ trợ alpha; JPG/BMP dùng nền trắng.
- Kích thước resize tính toán vượt 100 megapixel bị từ chối; giới hạn này không phải giới hạn RAM tổng thể. Giảm workers khi xử lý ảnh lớn.
- Dung lượng tổng hợp trong GUI chỉ tính các ảnh xử lý thành công.

## 8. Cấu trúc source và kiểm thử

```text
image-convert-pro/
├── image_convert/
│   ├── __init__.py
│   ├── __main__.py       # CLI / entry point
│   ├── core.py           # Xử lý ảnh dùng chung
│   └── gui.py            # PySide6 / background worker
├── scripts/
│   └── build-deb.sh      # Đóng gói Debian
├── tests/
│   └── test_core.py
├── requirements.txt
└── README.md
```

```bash
source .venv/bin/activate
python -m unittest discover -s tests -v
python -m compileall -q image_convert
```

Trước release, kiểm thử thủ công GUI trên Ubuntu: mở app, kéo thả, preview, thử bốn mode, kiểm tra ảnh trong suốt, giới hạn KB, tên trùng, lỗi ảnh hỏng và chạy CLI. Kiểm thử cài đặt/gỡ trên Ubuntu sạch. Core tests từng chạy thành công trong môi trường build ban đầu; GUI và cài đặt Ubuntu thực tế chưa được xác minh trong môi trường đó.

## 9. Build Debian package

```bash
sudo apt install -y dpkg
bash scripts/build-deb.sh
ls -lh dist/
dpkg-deb --info dist/image-convert-pro_1.0.0_all.deb
dpkg-deb --contents dist/image-convert-pro_1.0.0_all.deb
```

Output: `dist/image-convert-pro_1.0.0_all.deb`. Architecture `all` vì package chứa source Python; dependency native phải tương thích máy đích. Package cài launcher `/usr/bin/image-convert-pro`, source `/usr/lib/image-convert-pro/` và desktop entry. Dependency: `python3`, `python3-pil`, `python3-pyside6.qtwidgets`. Bản Pillow hệ thống có thể khác requirements của virtualenv; cần kiểm thử trên distro đích.

## 10. Quản lý GitHub

Nếu chưa tạo repository, từ thư mục project:

```bash
git init
git branch -M main
# Tạo .gitignore trước khi git add.
git add .
git commit -m 'feat: initialize image-convert-pro v1.0.0'
gh auth login
gh repo create image-convert-pro --private --source=. --remote=origin --push
```

Nếu đã tạo repo thì không chạy lại bước trên. Kiểm tra bằng `git remote -v`, `gh repo view --web`. Với organization, dùng `TEN_ORG/image-convert-pro` khi tạo. Cấp quyền team tại Settings → Collaborators and teams. Khuyến nghị private cho công cụ nội bộ.

`.gitignore` đề xuất:

```gitignore
.venv/
__pycache__/
*.pyc
.pytest_cache/
.env
build/
dist/
*.deb
*.log
output/
wheels/
```

Quy trình thay đổi: tạo branch `feature/...` hoặc `fix/...`, sửa code, chạy test, commit, push và tạo Pull Request vào `main`. Không commit file `.deb`; dùng Release assets.

## 11. Phát hành phiên bản (GitHub Releases)

### Release lần đầu v1.0.0

Từ repo đã push lên GitHub, sau khi test và build:

```bash
git switch main
git pull --ff-only
bash scripts/build-deb.sh
gh release create v1.0.0 dist/image-convert-pro_1.0.0_all.deb \
  --target main --title 'Image Convert Pro v1.0.0' --generate-notes
```

Lệnh tạo tag nếu chưa tồn tại và upload file `.deb` vào Assets. Kiểm tra `gh release list` và `gh release view v1.0.0`. Nếu release đã tồn tại nhưng thiếu asset, dùng `gh release upload v1.0.0 dist/image-convert-pro_1.0.0_all.deb`.

### Release bản mới (ví dụ v1.0.1)

Quy ước SemVer: PATCH sửa lỗi, MINOR thêm tính năng tương thích, MAJOR thay đổi không tương thích.

1. Merge code đã review vào main; cập nhật README/changelog nếu cần.
2. Sửa **cả hai vị trí** version trong `scripts/build-deb.sh`: `Version: 1.0.1` và tên output `dist/image-convert-pro_1.0.1_all.deb`. Script hiện đang hardcode version, chưa tự lấy từ Git tag.
3. Chạy test và build; commit/push các thay đổi trước khi tạo tag.

```bash
git switch main
git pull --ff-only
# Sau khi sửa version và tài liệu:
python -m unittest discover -s tests -v
bash scripts/build-deb.sh
git add scripts/build-deb.sh README.md
git commit -m 'chore: prepare release v1.0.1'
git push origin main
git tag -a v1.0.1 -m 'Image Convert Pro v1.0.1'
git push origin v1.0.1
gh release create v1.0.1 dist/image-convert-pro_1.0.1_all.deb \
  --verify-tag --title 'Image Convert Pro v1.0.1' --generate-notes
```

Không chạy lại lệnh tạo tag/release đã tồn tại; không sửa tag đã phát hành. Kiểm tra file asset đúng phiên bản và thử cài trước khi thông báo team. GitHub Actions tự động test/build/release là hướng nâng cấp, chưa có workflow trong source hiện tại.

## 12. Cập nhật và gỡ cài đặt

```bash
# Sau khi tải bản mới từ Releases
sudo apt install ./image-convert-pro_1.0.1_all.deb
# Kiểm tra phiên bản package
dpkg-query -W image-convert-pro
# Gỡ ứng dụng
sudo apt remove image-convert-pro
```

Với source: `git pull --ff-only`, kích hoạt `.venv`, chạy `python -m pip install -r requirements.txt`. Gỡ package không xóa ảnh trong thư mục output của người dùng.

## 13. Xử lý lỗi thường gặp

| Lỗi | Cách xử lý |
|---|---|
| `Could not resolve to a Repository` | Thay TEN_OWNER bằng owner thật; kiểm tra `git remote -v`, `gh auth status`, quyền repo private |
| Không tìm thấy release | `gh release list`; kiểm tra tag và quyền truy cập |
| Không tìm thấy `.deb` | Kiểm tra Assets, thư mục hiện tại bằng `ls`, hoặc build lại |
| `Unable to locate package python3-pyside6.qtwidgets` | Dùng phương pháp source/venv |
| `ModuleNotFoundError: PySide6` | Kích hoạt đúng virtualenv, cài requirements |
| Qt xcb / display error | Kiểm tra `libxcb-cursor0`, `libegl1`, `libgl1` và desktop session; server headless nên dùng CLI |
| `Cannot meet size limit` | Tăng Max KB, giảm kích thước hoặc chuyển WebP/JPG |
| `No supported images found` | Kiểm tra đường dẫn, extension và ảnh có nằm trong thư mục con không |
| `Invalid numeric settings` | Kiểm tra width/height, quality, workers và max KB |
| `This mode requires width and height` | Nhập đủ hai chiều hoặc chọn fit |
| CSV `FileExistsError` | Dùng tên CSV mới; kiểm tra ảnh đã xuất trước khi chạy lại |

Khi báo lỗi cho developer, gửi phiên bản Ubuntu (`lsb_release -ds`), Python (`python3 --version`), phiên bản package hoặc Git commit, thông số convert và thông báo lỗi. Không gửi ảnh riêng tư nếu không cần thiết.
