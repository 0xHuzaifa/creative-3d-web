#!/usr/bin/env python3
"""Prepare a video clip for buttery scroll-scrubbing via FFmpeg.

Modes:
  webp  Extract individual WebP frames for <canvas> scroll scrubbing (best feel,
        zero reverse-seek lag; recommended 90-150 frames max for iOS Safari).
  mp4   Re-encode a single H.264 MP4 with dense keyframes (-g 1 by default)
        for <video> scrubbing when serving individual frames isn't feasible.

Examples:
  python extract_frames.py hero.mp4 --out public/frames --mode webp --fps 24 --width 1280
  python extract_frames.py hero.mp4 --out public/scrub.mp4 --mode mp4 --gop 1 --width 1280
  python extract_frames.py hero.mp4 --out public/frames --mode webp --dry-run
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def build_command(args: argparse.Namespace) -> list[str]:
    ffmpeg = shutil.which("ffmpeg") or "ffmpeg"
    input_path = Path(args.input)

    if args.mode == "webp":
        out_dir = Path(args.out)
        pattern = str(out_dir / "frame_%04d.webp")
        vf_parts = [f"fps={args.fps}", f"scale={args.width}:-2"]
        cmd = [
            ffmpeg,
            "-y",
            "-i",
            str(input_path),
            "-an",
            "-vf",
            ",".join(vf_parts),
            "-c:v",
            "libwebp",
            "-quality",
            str(args.quality),
            "-compression_level",
            "4",
            pattern,
        ]
        if args.max_frames:
            cmd.insert(cmd.index(pattern), "-frames:v")
            cmd.insert(cmd.index(pattern), str(args.max_frames))
        return cmd

    out_file = Path(args.out)
    vf_parts = [f"scale={args.width}:-2", f"fps={args.fps}"]
    return [
        ffmpeg,
        "-y",
        "-i",
        str(input_path),
        "-an",
        "-vf",
        ",".join(vf_parts),
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-g",
        str(args.gop),
        "-crf",
        str(args.crf),
        "-movflags",
        "+faststart",
        str(out_file),
    ]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert a video into a scroll-safe WebP sequence or dense-keyframe MP4."
    )
    parser.add_argument("input", help="Source video file (mp4, mov, webm, etc.).")
    parser.add_argument(
        "--out",
        required=True,
        help="Output directory (for --mode webp) or output file path (for --mode mp4).",
    )
    parser.add_argument(
        "--mode",
        choices=("webp", "mp4"),
        default="webp",
        help="Output strategy: 'webp' canvas sequence (recommended) or 'mp4' dense-keyframe video.",
    )
    parser.add_argument("--fps", type=int, default=24, help="Target frames per second (default: 24).")
    parser.add_argument("--width", type=int, default=1280, help="Target width in pixels (default: 1280).")
    parser.add_argument("--quality", type=int, default=80, help="WebP quality 1-100 (default: 80).")
    parser.add_argument(
        "--max-frames",
        type=int,
        default=150,
        help="Cap extracted WebP frames to protect mobile memory (default: 150; 0 disables cap).",
    )
    parser.add_argument("--gop", type=int, default=1, help="MP4 keyframe interval (default: 1 = all I-frames).")
    parser.add_argument("--crf", type=int, default=23, help="MP4 H.264 CRF quality (default: 23).")
    parser.add_argument("--dry-run", action="store_true", help="Print the FFmpeg command without running it.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path = Path(args.input)

    if not args.dry_run and not input_path.is_file():
        print(f"Error: input file not found: {input_path}", file=sys.stderr)
        return 1

    if not args.dry_run and shutil.which("ffmpeg") is None:
        print("Error: ffmpeg is not installed or not on PATH.", file=sys.stderr)
        return 1

    cmd = build_command(args)
    if args.dry_run:
        print(" ".join(cmd))
        return 0

    if args.mode == "webp":
        Path(args.out).mkdir(parents=True, exist_ok=True)
    else:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)

    result = subprocess.run(cmd)
    if result.returncode != 0:
        return result.returncode

    if args.mode == "webp":
        frames = sorted(Path(args.out).glob("frame_*.webp"))
        total_mb = sum(f.stat().st_size for f in frames) / (1024 * 1024)
        print(f"Extracted {len(frames)} WebP frames ({total_mb:.2f} MB) into {args.out}")
        if len(frames) > 150:
            print("Warning: >150 frames may spike memory on iOS Safari. Consider lowering --fps or --max-frames.")
    else:
        size_mb = Path(args.out).stat().st_size / (1024 * 1024)
        print(f"Encoded dense-keyframe MP4 ({size_mb:.2f} MB) to {args.out}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
