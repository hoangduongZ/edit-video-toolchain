# Quy tắc Quản lý `edit-video-toolchain`

Repo này chỉ dùng để quản lý và lưu trữ các công cụ dựng video mã nguồn mở được clone về (`tools/`), tách biệt hoàn toàn khỏi repo dự án `../edit-video/`.

## Nguyên tắc bắt buộc
1. **Không đặt dự án video (`projects/`), footage (`input/`), nhạc nền (`share/`) hay thành phẩm (`output/`) trong repo này.** Toàn bộ tài liệu dự án thuộc về `../edit-video/`.
2. **Không sửa trực tiếp mã nguồn upstream trong `tools/*/`.** Nếu cần wrapper hoặc script tùy biến, đặt ở `../edit-video/scripts/`.
3. **Không commit các thư mục clone nặng hoặc môi trường ảo** (`tools/*/`, `.venv/`, `node_modules/`, checkpoint `.pth`/`.onnx`). Danh mục tool chuẩn được quản lý bằng `tools.json` và đồng bộ qua `python3 scripts/sync_tools.py`.
4. **Cập nhật `tools.json` và `tools/tools.md`** mỗi khi bổ sung hoặc gỡ bỏ một công cụ mới.
