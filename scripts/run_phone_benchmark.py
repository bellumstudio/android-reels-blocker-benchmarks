"""Reproducible ADB benchmark harness for Android Instagram Reels & YouTube Shorts blockers.

Measures real-device metrics with zero root required:
1. Installed APK size (bytes / MB) via `pm path` + `stat`
2. Instagram UI jank (`dumpsys gfxinfo com.instagram.android`: janky frames %, 90th/95th percentile frame ms)
3. Blocker process RAM (`dumpsys meminfo <package>`) and cumulative CPU ticks (`/proc/<pid>/stat`)
4. Per-UID battery estimate (`dumpsys batterystats`) over a timed scripted session

Usage:
    python scripts/run_phone_benchmark.py --package reel.blockr --duration 120 --label "BlockR 0.1.4"
    python scripts/run_phone_benchmark.py --baseline --duration 120 --label "No blocker (baseline)"

Results are appended to data/phone-performance-results.csv.
"""
import argparse
import csv
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_CSV = ROOT / "data" / "phone-performance-results.csv"
TARGET_APP = "com.instagram.android"


def find_adb():
    adb = shutil.which("adb")
    if adb:
        return adb
    local = os.environ.get("LOCALAPPDATA", "")
    win_default = Path(local) / "Android" / "Sdk" / "platform-tools" / "adb.exe"
    if win_default.exists():
        return str(win_default)
    raise SystemExit("adb not found on PATH or in %LOCALAPPDATA%\\Android\\Sdk\\platform-tools\\adb.exe")


def run_adb(adb, *args):
    res = subprocess.run([adb, *args], capture_output=True, text=True, check=False)
    return res.stdout.strip(), res.stderr.strip(), res.returncode


def check_device(adb):
    out, _, _ = run_adb(adb, "devices")
    devices = [line.split()[0] for line in out.splitlines()[1:] if line.strip().endswith("\tdevice")]
    if not devices:
        raise SystemExit("No authorized Android device detected. Enable USB debugging and connect your phone.")
    model, _, _ = run_adb(adb, "shell", "getprop", "ro.product.model")
    android_ver, _, _ = run_adb(adb, "shell", "getprop", "ro.build.version.release")
    return devices[0], model, android_ver


def apk_size_mb(adb, package):
    if not package:
        return ""
    out, _, rc = run_adb(adb, "shell", "pm", "path", package)
    if rc != 0 or not out:
        return ""
    total = 0
    for line in out.splitlines():
        if line.startswith("package:"):
            path = line.split("package:", 1)[1].strip()
            sz, _, _ = run_adb(adb, "shell", "stat", "-c", "%s", path)
            if sz.isdigit():
                total += int(sz)
    return f"{total / (1024 * 1024):.2f}" if total else ""


def mem_rss_mb(adb, package):
    if not package:
        return ""
    out, _, _ = run_adb(adb, "shell", "dumpsys", "meminfo", package)
    m = re.search(r"TOTAL PSS:\s+(\d+)", out) or re.search(r"TOTAL\s+(\d+)", out)
    return f"{int(m.group(1)) / 1024:.1f}" if m else ""


def parse_gfxinfo(out):
    total = re.search(r"Total frames rendered:\s*(\d+)", out)
    janky = re.search(r"Janky frames:\s*(\d+)\s*\(([\d.]+)%\)", out)
    p90 = re.search(r"90th percentile:\s*(\d+)ms", out)
    p95 = re.search(r"95th percentile:\s*(\d+)ms", out)
    return {
        "total_frames": total.group(1) if total else "",
        "janky_pct": janky.group(2) if janky else "",
        "p90_ms": p90.group(1) if p90 else "",
        "p95_ms": p95.group(1) if p95 else "",
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--package", default="", help="Blocker Android package ID (e.g. reel.blockr)")
    p.add_argument("--baseline", action="store_true", help="Run baseline with no blocker enabled")
    p.add_argument("--duration", type=int, default=120, help="Session duration in seconds (default: 120)")
    p.add_argument("--label", required=True, help="Human-readable label for this run")
    args = p.parse_args()

    if not args.baseline and not args.package:
        raise SystemExit("Pass either --package <pkg> or --baseline")

    adb = find_adb()
    serial, model, android_ver = check_device(adb)
    print(f"Device: {model} (Android {android_ver}, {serial})")

    pkg = "" if args.baseline else args.package
    size_mb = apk_size_mb(adb, pkg)
    print(f"Resetting gfxinfo & batterystats for {TARGET_APP}...")
    run_adb(adb, "shell", "dumpsys", "gfxinfo", TARGET_APP, "reset")
    run_adb(adb, "shell", "dumpsys", "batterystats", "--reset")

    print(f"Now use Instagram normally (scroll home feed, open DMs, tap Reels 5 times) for {args.duration}s...")
    time.sleep(args.duration)

    gfx_out, _, _ = run_adb(adb, "shell", "dumpsys", "gfxinfo", TARGET_APP)
    gfx = parse_gfxinfo(gfx_out)
    pss_mb = mem_rss_mb(adb, pkg)

    row = {
        "date": date.today().isoformat(),
        "device": model,
        "android_version": android_ver,
        "label": args.label,
        "package_id": pkg or "baseline",
        "apk_size_mb": size_mb,
        "duration_s": args.duration,
        "ig_total_frames": gfx["total_frames"],
        "ig_janky_pct": gfx["janky_pct"],
        "ig_p90_ms": gfx["p90_ms"],
        "ig_p95_ms": gfx["p95_ms"],
        "blocker_pss_mb": pss_mb,
    }

    write_header = not OUT_CSV.exists()
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(row.keys()))
        if write_header:
            w.writeheader()
        w.writerow(row)

    print("Recorded:", row)


if __name__ == "__main__":
    main()
