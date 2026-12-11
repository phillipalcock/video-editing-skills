#!/usr/bin/env python3
"""Create the hub project skeleton and the files table.

Usage: python tools/skeleton.py PROJECT_DIR [MEDIA_FILE ...]
Creates raw/ transcripts/ plans/ assets/ renders/ exports/ qa/, a files.md
listing each media file's duration, resolution and fps (probe with ffprobe),
and a delivery.md started now, not reconstructed at the end.
"""
import os, subprocess, sys

def probe(path):
    out = subprocess.run(["ffprobe","-v","error","-show_entries",
        "format=duration:stream=width,height,r_frame_rate,codec_type",
        "-of","default=noprint_wrappers=1",path], capture_output=True, text=True)
    return out.stdout.strip().replace("\n", ", ")

def main():
    root = sys.argv[1]; media = sys.argv[2:]
    for d in ["raw","transcripts","plans","assets","renders","exports","qa"]:
        os.makedirs(os.path.join(root, d), exist_ok=True)
    lines = ["# Files", "", "Every media file in this job, measured, with the choice stated.", ""]
    for m in media:
        lines.append(f"- `{m}`: {probe(m)}")
    lines += ["", "Choice: [which file is the raw footage, which is the sample, how many Shorts]"]
    open(os.path.join(root, "files.md"), "w").write("\n".join(lines) + "\n")
    delivery = os.path.join(root, "delivery.md")
    if not os.path.exists(delivery):
        open(delivery, "w").write("# Delivery\n\nWritten as the job goes.\n\n## Skills read or installed\n\n[list them: the conductor's step 3]\n\n## Decisions\n\n## Checks\n\n## Deviations\n")
    print("skeleton ready in", root)
if __name__ == "__main__":
    main()
