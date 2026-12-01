# Website Bình Tiến Crane – mã nguồn

Trình tạo website tĩnh cho **https://binhtiencrane.com** (5 ngôn ngữ: vi, en, ko, zh, ja).

- Nhánh `source` (nhánh này): mã nguồn.
- Nhánh `main`: website đã build, GitHub Pages phục vụ trực tiếp. **Không sửa tay nhánh main** – sửa ở đây rồi chạy `deploy.sh`.

## Cấu trúc
| File / thư mục | Nội dung |
|---|---|
| `content.py` | Công ty (CO), thiết bị (EQUIP), dịch vụ (SERVICES), dự án (PROJECTS, REFS), FAQ, quy trình, nhận xét, tiêu đề/mô tả SEO (PAGES), nhãn giao diện (UI) – tiếng Việt + Anh |
| `content2.py` | Lĩnh vực (INDUSTRIES), An toàn (SAFETY), Tuyển dụng (CAREERS), Khu vực (AREAS), chữ trang chủ/giới thiệu (HOME, ABOUT), mẫu câu (TEXT) |
| `articles.py` | Bài Tin tức (chỉ vi/en). Link nội bộ viết dạng `/vi/...` |
| `i18n/ko.json`, `zh.json`, `ja.json` | Bản dịch Hàn/Trung/Nhật. Khóa = đường dẫn của mục trong content (vd `EQUIP.0.desc`), thêm `__UI__`, `__REFS__`, `__PLACES__`. Thiếu khóa → tự dùng tiếng Anh, build in cảnh báo |
| `i18n_tools.py` | Lớp nạp bản dịch |
| `build.py` | Sinh website vào `dist/` |
| `static/` | CSS, JS, font, ảnh WebP, ảnh OG (img/og/*.jpg), logo, logo khách hàng, Leaflet → copy thành `dist/assets/` |
| `root/` | File đặt ở gốc site: `googled812a515eeceab7c.html` (xác minh Google Search Console – **không xoá**) |
| `deploy.sh` | Build + đẩy `dist/` lên nhánh `main` |
| `tools/` | `sitediff.py` so 2 bản build, `hdiff.py` so 1 trang |

## Làm việc
```bash
pip install pillow
python3 build.py              # -> dist/ (bản thật)
python3 build.py --preview    # -> preview/ (link index.html, xem offline)
./deploy.sh "Mô tả thay đổi"  # đưa lên binhtiencrane.com
```
Trước khi deploy nên so với bản đang chạy:
```bash
git clone --depth 1 -b main https://github.com/nmhoangbt/binhtiencrane-website /tmp/live
python3 tools/sitediff.py dist /tmp/live          # liệt kê file khác
python3 tools/hdiff.py dist /tmp/live vi/gioi-thieu   # xem chi tiết 1 trang
```

## Quy tắc nội dung (bắt buộc)
- Logo luôn **đỏ trên nền trắng**.
- **Không** ghi số tấn, số lượng thiết bị, số nhân sự – chỉ số chung (300+, 30+, 24/7).
- **Không** đăng số máy bàn / fax; chỉ hotline 0984 789 899.
- Địa chỉ: Văn phòng Số 43 Lê Lai, Phường Ngô Quyền, TP Hải Phòng (T2–T7 8:00–18:00); Xưởng Số 156 Đường Chùa Vẽ (Đường Đình Vũ), Phường Đông Hải, Hải Phòng (T2–T7 7:00–18:00).
- Sửa chữ tiếng Việt/Anh trong `content*.py` thì cập nhật luôn bản dịch tương ứng trong `i18n/*.json`.

## Ghi chú kỹ thuật
- URL ko/zh/ja dùng slug tiếng Anh (`/ko/crawler-crane-rental/`); hreflang của zh là `zh-Hans`.
- Tiêu đề trang: thêm ` | Bình Tiến Crane` nếu tổng ≤ 66 ký tự.
- Redirect URL cũ: `_redirects` (Netlify/Cloudflare), `.htaccess` (Apache), `web.config` (IIS – hosting Tenten dự phòng) và trang chuyển hướng tĩnh cho GitHub Pages; danh sách ở biến `R` trong `build.py`.
- Bản đồ: Leaflet ở trang chủ/dự án; Google Maps nhúng ở trang Liên hệ (CID hồ sơ Google trong `CO`).
- Mã nguồn này được dựng lại ngày 01/12/2026 từ website đang chạy và đã kiểm tra: build ra giống hệt 496/496 file.
