#!/usr/bin/env python3
"""Quick CLI wrapper for VieNeu-TTS v3 Turbo (preset voices or instant cloning)."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from vieneu import Vieneu


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthesize speech with VieNeu-TTS v3 Turbo.")
    parser.add_argument("--list-voices", action="store_true", help="List all built-in voices.")
    parser.add_argument("--text", default=None, help="Vietnamese/English text to speak.")
    parser.add_argument("--voice", default="Hải Đăng", help="Built-in voice name (default: Hải Đăng).")
    parser.add_argument("--ref-audio", default=None, help="Optional 3-8s WAV/MP3 for instant voice cloning.")
    parser.add_argument("--output", type=Path, default=Path("outputs/custom.wav"), help="Output WAV path.")
    parser.add_argument("--temperature", type=float, default=0.8, help="Sampling temperature (default: 0.8).")
    args = parser.parse_args()

    tts = Vieneu()
    if args.list_voices:
        for idx, (label, vid) in enumerate(tts.list_preset_voices(), start=1):
            print(f"{idx:2d}. {label}  (voice=\"{vid}\")")
        return 0

    if not args.text:
        parser.error("Provide --text or --list-voices.")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    if args.ref_audio:
        audio = tts.infer(args.text, ref_audio=args.ref_audio, denoise=True, temperature=args.temperature)
    else:
        audio = tts.infer(args.text, voice=args.voice, temperature=args.temperature)
    elapsed = time.time() - t0
    tts.save(audio, str(args.output))

    dur = len(audio) / 48000.0 if len(audio) else 0.0
    rtf = elapsed / dur if dur > 0 else 0.0
    print(f"Saved: {args.output.resolve()} | duration={dur:.2f}s | time={elapsed:.2f}s | RTF={rtf:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
