#!/usr/bin/env python3
"""Generate the hub's synthetic test clip: known tones at known times.

Usage: python tools/make_test_clip.py [OUT.mp4]
30s, 1080x1920, colour bars with a counter, a 440Hz beep at 2s, 12s, 22s.
Use it with examples/test-project to verify a setup end to end.
"""
import subprocess, sys
out = sys.argv[1] if len(sys.argv) > 1 else "test-clip.mp4"
subprocess.run(["ffmpeg","-y","-v","error",
    "-f","lavfi","-i","testsrc2=size=1080x1920:rate=30:duration=30",
    "-f","lavfi","-i","sine=frequency=440:duration=30",
    "-filter_complex","[1:a]volume='if(between(t,2,2.5)+between(t,12,12.5)+between(t,22,22.5),0.8,0)':eval=frame[a]",
    "-map","0:v","-map","[a]","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-ac","2","-shortest",out], check=True)
print("wrote", out)
