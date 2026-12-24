# VieNeu-TTS v3 Turbo — Mẫu Giọng Tiếng Việt (Antigravity Remote Resources)

Kho lưu trữ các file âm thanh mẫu được tạo bằng mô hình mã nguồn mở **VieNeu-TTS v3 Turbo** (`pnnbao-ump/VieNeu-TTS-v3-Turbo`, giấy phép Apache-2.0, chạy ONNX CPU không cần GPU).

## Nghe trực tiếp trên iPhone / Trình duyệt (MP3 44.1 kHz)

| Miền | Giọng | Phong cách | Thời lượng | Link mở nghe trực tiếp (MP3) | Bản gốc 48 kHz (WAV) |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Bắc** | ⭐ Hải Đăng | Nam · Tự nhiên + `[cười]` | 9.28s | [Nghe 01_bac_hai_dang.mp3](https://raw.githubusercontent.com/lovebmt/tuner-on-resource-from-antigravity-remote/main/audio/01_bac_hai_dang.mp3) | [01_bac_tu_nhien_cam_xuc.wav](https://raw.githubusercontent.com/lovebmt/tuner-on-resource-from-antigravity-remote/main/audio/wav_48khz/01_bac_tu_nhien_cam_xuc.wav) |
| **Nam** | ⭐ Thùy Dung | Nữ · Tin tức / TikTok | 8.08s | [Nghe 02_nam_thuy_dung.mp3](https://raw.githubusercontent.com/lovebmt/tuner-on-resource-from-antigravity-remote/main/audio/02_nam_thuy_dung.mp3) | [02_nam_tin_tuc_tiktok.wav](https://raw.githubusercontent.com/lovebmt/tuner-on-resource-from-antigravity-remote/main/audio/wav_48khz/02_nam_tin_tuc_tiktok.wav) |
| **Trung** | ⭐ Quang Sơn | Nam · Tự nhiên + Việt–Anh | 11.52s | [Nghe 03_trung_quang_son.mp3](https://raw.githubusercontent.com/lovebmt/tuner-on-resource-from-antigravity-remote/main/audio/03_trung_quang_son.mp3) | [03_trung_tu_nhien.wav](https://raw.githubusercontent.com/lovebmt/tuner-on-resource-from-antigravity-remote/main/audio/wav_48khz/03_trung_tu_nhien.wav) |

## Văn bản đã đọc trong 3 mẫu thử

1. **⭐ Hải Đăng (Bắc)**:
   > `[cười]` Xin chào các bạn! Hôm nay mình đang chạy thử VieNeu TTS v3 Turbo ngay trên CPU. Giọng đọc 48 kilohertz nghe rất tự nhiên và mượt mà đúng không nào?
2. **⭐ Thùy Dung (Nam)**:
   > Chào cả nhà! Nếu bạn đang tìm một công cụ tạo giọng nói tiếng Việt miễn phí để làm video TikTok và YouTube Shorts, hãy thử ngay VieNeu TTS v3 Turbo nhé!
3. **⭐ Quang Sơn (Trung)**:
   > Trời hôm nay thật mát mẻ. Mô hình này hỗ trợ cả giọng miền Bắc, miền Trung và miền Nam, lại có thể đọc xen kẽ tiếng Anh như AI, API và TikTok rất trôi chảy.

## Chạy lại trên máy tính cá nhân

```bash
pip install vieneu
python3 scripts/speak.py --voice "Hải Đăng" --text "Xin chào các bạn!" --output output.wav
```

Nguồn mô hình gốc: [pnnbao97/VieNeu-TTS](https://github.com/pnnbao97/VieNeu-TTS) · [Hugging Face](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo) (Apache-2.0).
