#!/usr/bin/env python3
"""Video Editing Skills hub: machine check.

Run at setup. Reports what this machine can do and which transcription
route the hub will use, so nothing is discovered mid-job.

Usage: python tools/doctor.py
"""
import shutil
import subprocess
import sys

def check_ffmpeg():
    path = shutil.which("ffmpeg")
    if not path:
        return None, "ffmpeg: NOT FOUND (install ffmpeg and put it on PATH)"
    out = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True)
    first = out.stdout.splitlines()[0] if out.stdout else "unknown version"
    return path, f"ffmpeg: {first}"

def check_packages():
    wanted = ["whisper", "faster_whisper", "whisperx", "stable_ts", "cv2", "PIL", "numpy", "scipy"]
    found, missing = [], []
    for name in wanted:
        try:
            __import__(name)
            found.append(name)
        except Exception:
            missing.append(name)
    return found, missing

def check_vram_gb():
    if not shutil.which("nvidia-smi"):
        return None
    try:
        out = subprocess.run(
            ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"],
            capture_output=True, text=True)
        return int(out.stdout.strip().splitlines()[0]) / 1024.0
    except Exception:
        return None

def main():
    print("Video Editing Skills hub: doctor")
    print(f"python: {sys.version.split()[0]}")
    _, ff = check_ffmpeg()
    print(ff)
    found, missing = check_packages()
    print("python packages found:", ", ".join(found) if found else "none")
    if missing:
        print("python packages missing:", ", ".join(missing))
    vram = check_vram_gb()
    if vram is None:
        print("gpu: no NVIDIA GPU detected")
        ladder = "large-v3 on CPU, clip ranges only"
    elif vram >= 10:
        ladder = "large-v3 on GPU"
    elif vram >= 5.5:
        ladder = "faster-whisper large-v3 int8 on GPU (install faster-whisper if missing)"
    else:
        ladder = "large-v3 on CPU, clip ranges only, never the whole video"
    if vram is not None:
        print(f"gpu vram: {vram:.1f} GB")
    print("transcription route:", ladder)
    if sys.platform.startswith("win"):
        print("windows note: call the Whisper Python API with PYTHONIOENCODING=utf-8; the whisper CLI can crash on --help under cp1252.")
    print("aligner:", "whisperx or stable-ts if installed, else large-v3 word timestamps plus envelope refinement (see skills/cutting/word-align)")

def check_second_hub():
    """Warn if another hub copy sits beside or above this one (run 2, N1)."""
    import os
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for cand in [os.path.dirname(here), os.getcwd()]:
        if os.path.abspath(cand) == os.path.abspath(here):
            continue
        if os.path.exists(os.path.join(cand, "manifest.json")) and os.path.isdir(os.path.join(cand, "orchestrator")):
            print(f"WARNING: a second hub copy was found at {cand}. Sessions started there read stale rules. Archive or delete one copy, and work from a single hub.")


def check_manifest():
    """Every file the manifest points at must exist (a pull mid-update once
    caught the manifest listing a deleted effect)."""
    import json, os
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    mpath = os.path.join(here, "manifest.json")
    if not os.path.exists(mpath):
        print("manifest: NOT FOUND next to tools/"); return
    m = json.load(open(mpath))
    missing = []
    def walk(node):
        if isinstance(node, dict):
            for k, v in node.items():
                if k == "file" and isinstance(v, str):
                    if not os.path.exists(os.path.join(here, v)): missing.append(v)
                else: walk(v)
        elif isinstance(node, list):
            for v in node: walk(v)
    walk(m.get("styles", {})); walk(m.get("top10", {}))
    for name, path in m.get("skills", {}).items():
        if not os.path.exists(os.path.join(here, path, "SKILL.md")):
            missing.append(path + "/SKILL.md")
    if missing:
        print("manifest: BROKEN, missing files:", ", ".join(sorted(set(missing))))
        print("pull the latest hub; if it persists, the repo is mid-update, wait and pull again.")
    else:
        print(f"manifest: version {m.get('version','?')}, all {len(m.get('skills',{}))} skills and {len(m.get('styles',{}))} styles present")

if __name__ == "__main__":
    main()
    check_second_hub()
    check_manifest()
