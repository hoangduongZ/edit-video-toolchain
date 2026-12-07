# edit-video-toolchain

Kho công cụ dựng & xử lý video mã nguồn mở được clone về riêng biệt, phục vụ cho repo dựng dự án `../edit-video/`.

## Cấu trúc thư mục

```text
edit-video-toolchain/
├── AGENTS.md              # Quy tắc quản lý toolchain cho AI Agent
├── README.md              # Hướng dẫn sử dụng & đồng bộ tool
├── tools.json             # Danh mục các repo upstream
├── scripts/
│   └── sync_tools.py      # Kiểm tra trạng thái, clone mới hoặc cập nhật tool
└── tools/                 # Thư mục chứa mã nguồn các tool được clone về (gitignored)
    ├── FFmpeg/
    ├── RobustVideoMatting/
    ├── hyperframes/
    ├── piper/
    ├── remotion/
    ├── vieneu-tts/
    ├── whisper/
    ├── yt-dlp/
    └── tools.md
```

## Lệnh nhanh

```bash
# Kiểm tra trạng thái các tool hiện có trong tools/
python3 scripts/sync_tools.py status

# Clone các tool còn thiếu từ upstream vào tools/
python3 scripts/sync_tools.py bootstrap

# Cập nhật các tool có git checkout
python3 scripts/sync_tools.py update
```

## Kết nối với repo `edit-video`

Đặt `edit-video-toolchain/` nằm cạnh `edit-video/`:

```text
MEDIA/
├── edit-video/            # Repo chuyên dựng dự án (projects/, share/, scripts/)
└── edit-video-toolchain/  # Repo chuyên chứa tool (tools/)
```

Repo `edit-video` mặc định tự tìm toolchain tại `../edit-video-toolchain/tools` (có thể ghi đè bằng biến môi trường `VIDEO_TOOLS_DIR`).
