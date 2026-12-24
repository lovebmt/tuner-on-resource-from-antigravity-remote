#!/usr/bin/env python3
"""Download VieNeu-TTS v3 Turbo, list all preset voices, and run benchmark samples."""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from vieneu import Vieneu

OUT_DIR = Path("/home/antigravity/vieneu-tts-demo/outputs")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def main() -> int:
    t_init = time.time()
    tts = Vieneu()  # Default: VieNeu-TTS v3 Turbo (48 kHz), ONNX fp32 on CPU
    init_sec = time.time() - t_init

    voices = tts.list_preset_voices()
    voice_list = [{"label": label, "voice_id": vid} for label, vid in voices]
    available_names = {label for label, _ in voices} | {vid for _, vid in voices}

    def pick_voice(candidates: list[str], fallback_idx: int = 0) -> str:
        for name in candidates:
            if name in available_names:
                return name
        return voices[fallback_idx][1] if voices else ""

    samples = [
        {
            "filename": "01_bac_tu_nhien_cam_xuc.wav",
            "region": "Bắc",
            "voice": pick_voice(["Hải Đăng", "Phạm Tuyên", "Minh Quân"], 0),
            "text": (
                "[cười] Xin chào các bạn! Hôm nay mình đang chạy thử VieNeu TTS v3 Turbo "
                "ngay trên CPU. Giọng đọc 48 kilohertz nghe rất tự nhiên và mượt mà đúng không nào?"
            ),
        },
        {
            "filename": "02_nam_tin_tuc_tiktok.wav",
            "region": "Nam",
            "voice": pick_voice(["Thùy Dung", "Adam", "Mỹ Duyên"], min(1, len(voices) - 1)),
            "text": (
                "Chào cả nhà! Nếu bạn đang tìm một công cụ tạo giọng nói tiếng Việt miễn phí "
                "để làm video TikTok và YouTube Shorts, hãy thử ngay VieNeu TTS v3 Turbo nhé!"
            ),
        },
        {
            "filename": "03_trung_tu_nhien.wav",
            "region": "Trung",
            "voice": pick_voice(["Quang Sơn", "Ngọc Trân"], min(2, len(voices) - 1)),
            "text": (
                "Trời hôm nay thật mát mẻ. Mô hình này hỗ trợ cả giọng miền Bắc, miền Trung "
                "và miền Nam, lại có thể đọc xen kẽ tiếng Anh như AI, API và TikTok rất trôi chảy."
            ),
        },
    ]

    results = []
    sample_rate = 48000
    for item in samples:
        out_path = OUT_DIR / item["filename"]
        t0 = time.time()
        audio = tts.infer(item["text"], voice=item["voice"])
        elapsed = time.time() - t0
        tts.save(audio, str(out_path))

        duration_sec = len(audio) / sample_rate if len(audio) else 0.0
        rtf = elapsed / duration_sec if duration_sec > 0 else 0.0
        results.append(
            {
                "filename": item["filename"],
                "path": str(out_path),
                "region": item["region"],
                "voice": item["voice"],
                "text": item["text"],
                "elapsed_sec": round(elapsed, 3),
                "duration_sec": round(duration_sec, 3),
                "rtf": round(rtf, 3),
                "realtime_speed_x": round(1.0 / rtf, 2) if rtf > 0 else 0.0,
                "size_bytes": out_path.stat().st_size,
            }
        )

    summary = {
        "init_sec": round(init_sec, 2),
        "total_voices": len(voice_list),
        "voices": voice_list,
        "samples": results,
    }
    summary_path = OUT_DIR / "benchmark_summary.json"
    summary_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
