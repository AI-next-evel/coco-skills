#!/usr/bin/env python3
"""영상의 움직임 주기로 춤 BPM을 추정한다."""
import subprocess, os, shutil, sys
import numpy as np
from PIL import Image

def analyze(path):
    d = '/tmp/beat_frames'
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(['ffmpeg','-y','-v','error','-t','20','-i',path,
                    '-vf','fps=10,scale=90:160,format=gray',f'{d}/%04d.png'], check=True)
    files = sorted(os.listdir(d))
    frames = [np.asarray(Image.open(f'{d}/{f}'), dtype=float) for f in files]
    diff = np.array([np.abs(frames[i]-frames[i-1]).mean() for i in range(1,len(frames))])
    diff -= diff.mean()
    ac = np.correlate(diff, diff, 'full')[len(diff)-1:]
    cand = []
    for lag in range(3, 21):
        bpm = 600/lag
        if 70 <= bpm <= 180:
            cand.append((round(float(ac[lag]),1), round(bpm)))
    cand.sort(reverse=True)
    return cand[:3]

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p, analyze(p))
