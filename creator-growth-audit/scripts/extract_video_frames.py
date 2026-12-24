#!/usr/bin/env python3
"""Extract 0-5s opening frames and mid-video checkpoint frames from a local video file using ffmpeg."""

import argparse
import shutil
import subprocess
from pathlib import Path


def get_duration(video_path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    out = subprocess.check_output(cmd, text=True).strip()
    return float(out)


def extract_frame(video_path: Path, timestamp_s: float, out_path: Path):
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{timestamp_s:.2f}",
        "-i", str(video_path),
        "-frames:v", "1",
        "-q:v", "2",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video_path", type=Path, help="Path to local video file")
    parser.add_argument("--out-dir", type=Path, required=True, help="Directory to save extracted frames")
    parser.add_argument("--mid-points", type=int, default=4, help="Number of mid-video evenly spaced checkpoints")
    args = parser.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("Error: ffmpeg and ffprobe are required in PATH to extract video frames.")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    duration = get_duration(args.video_path)
    stem = args.video_path.stem

    opening_ts = [0.2, 1.0, 2.0, 3.0, 5.0]
    saved = []
    for t in opening_ts:
        if t < duration:
            out = args.out_dir / f"{stem}_open_{int(t) if t >= 1 else '0'}s.jpg"
            extract_frame(args.video_path, t, out)
            saved.append(str(out))

    if duration > 10 and args.mid_points > 0:
        step = (duration - 8) / (args.mid_points + 1)
        for idx in range(1, args.mid_points + 1):
            t = 6 + step * idx
            out = args.out_dir / f"{stem}_mid_{idx}_{int(t)}s.jpg"
            extract_frame(args.video_path, t, out)
            saved.append(str(out))

    print(f"Duration: {duration:.1f}s | Extracted {len(saved)} frames to {args.out_dir}")
    for path in saved:
        print(f" - {path}")


if __name__ == "__main__":
    main()
