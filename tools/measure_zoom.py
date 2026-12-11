#!/usr/bin/env python3
"""Measure in-shot zoom with ORB feature tracking (scale per frame).

Usage: python tools/measure_zoom.py VIDEO.mp4 START END
Reports cumulative scale change across the range: 1.00 means no zoom,
1.10 means a 10 percent push. Distinguishes animated zooms from hard cuts.
Requires OpenCV and numpy.
"""
import sys
try:
    import cv2
except ImportError:
    print("measure_zoom needs OpenCV (pip install opencv-python). Everything else in tools/ runs without it.")
    sys.exit(1)
import numpy as np

def main():
    video, start, end = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
    cap = cv2.VideoCapture(video)
    cap.set(cv2.CAP_PROP_POS_MSEC, start*1000)
    orb = cv2.ORB_create(800)
    prev_kp = prev_des = None
    scales = []
    while cap.get(cv2.CAP_PROP_POS_MSEC) <= end*1000:
        ok, frame = cap.read()
        if not ok: break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        kp, des = orb.detectAndCompute(gray, None)
        if prev_des is not None and des is not None and len(kp) > 20 and len(prev_kp) > 20:
            bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
            matches = sorted(bf.match(prev_des, des), key=lambda m: m.distance)[:80]
            if len(matches) >= 10:
                src = np.float32([prev_kp[m.queryIdx].pt for m in matches]).reshape(-1,1,2)
                dst = np.float32([kp[m.trainIdx].pt for m in matches]).reshape(-1,1,2)
                M, _ = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC)
                if M is not None:
                    scales.append(float(np.sqrt(abs(np.linalg.det(M[:2,:2])))))
        prev_kp, prev_des = kp, des
    cap.release()
    if scales:
        total = float(np.prod(scales))
        print(f"frames measured {len(scales)}, cumulative scale {total:.4f} "
              f"({'push-in' if total > 1.02 else 'pull-out' if total < 0.98 else 'no meaningful zoom; energy is from cuts'})")
    else:
        print("not enough trackable features in that range")
if __name__ == "__main__":
    main()
