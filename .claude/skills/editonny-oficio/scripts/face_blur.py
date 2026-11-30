#!/usr/bin/env python
# Borra (desfoque oval) o rosto rastreado. Uso: python face_blur.py IN.mp4 OUT.mp4 [DRAW]
import sys, subprocess, cv2, numpy as np

IN, OUT = sys.argv[1], sys.argv[2]
DRAW = sys.argv[3] if len(sys.argv) > 3 else ""   # filtro extra de video (ex: drawtext)
cap = cv2.VideoCapture(IN)
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print(f"in {W}x{H} @ {fps:.2f}fps frames={total}", flush=True)

cd = cv2.data.haarcascades
alt     = cv2.CascadeClassifier(cd + "haarcascade_frontalface_alt2.xml")
profile = cv2.CascadeClassifier(cd + "haarcascade_profileface.xml")

DS = 0.35                                   # detecta em escala reduzida (rapido)
dW, dH = int(W*DS), int(H*DS)
mn = (int(dW*0.12), int(dW*0.12))

def detect(gray_s):
    f = alt.detectMultiScale(gray_s, 1.1, 5, minSize=mn)
    if len(f): return max(f, key=lambda b: b[2]*b[3])
    for g in (gray_s, cv2.flip(gray_s, 1)):
        f = profile.detectMultiScale(g, 1.1, 4, minSize=mn)
        if len(f):
            b = max(f, key=lambda r: r[2]*r[3])
            if g is not gray_s: b = (dW-b[0]-b[2], b[1], b[2], b[3])
            return b
    return None

vf = ["-vf", DRAW] if DRAW else []
ff = subprocess.Popen(
    ["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24",
     "-s",f"{W}x{H}","-r",f"{fps}","-i","pipe:0","-i",IN,"-map","0:v","-map","1:a",
     *vf,"-c:v","libx264","-crf","20","-preset","medium","-pix_fmt","yuv420p",
     "-af","loudnorm=I=-14:TP=-1.0:LRA=11","-c:a","aac","-b:a","128k",
     "-movflags","+faststart", OUT], stdin=subprocess.PIPE)

box=None; a=0.35; i=0
while True:
    ok, fr = cap.read()
    if not ok: break
    i += 1
    gray = cv2.equalizeHist(cv2.cvtColor(cv2.resize(fr,(dW,dH)), cv2.COLOR_BGR2GRAY))
    d = detect(gray)
    if d is not None:
        x,y,w,h = [v/DS for v in d]
        cx,cy,s = x+w/2, y+h/2, max(w,h)
        box = [cx,cy,s] if box is None else [a*cx+(1-a)*box[0], a*cy+(1-a)*box[1], a*s+(1-a)*box[2]]
    if box is not None:
        cx,cy,s = box; s = min(s, W*0.5); hw = s*0.62
        # confina na fileira do meio (grade 9): nao toca cards (topo) nem legenda (base)
        TOP, BOT = int(H*0.42), int(H*0.64)
        x0,y0 = max(0,int(cx-hw)), max(TOP,int(cy-s*0.80))
        x1,y1 = min(W,int(cx+hw)), min(BOT,int(cy+s*0.80))
        if x1>x0 and y1>y0:
            roi = fr[y0:y1, x0:x1]; rw,rh = x1-x0, y1-y0
            sc = max(2, rw//10)                          # desfoque forte (encolhe ~10px e amplia)
            small = cv2.resize(roi,(max(1,rw//sc),max(1,rh//sc)),interpolation=cv2.INTER_AREA)
            blurred = cv2.resize(small,(rw,rh),interpolation=cv2.INTER_LINEAR)
            mask = np.zeros((rh,rw), np.uint8)
            cv2.ellipse(mask,(rw//2,rh//2),(int(rw*0.50),int(rh*0.54)),0,0,360,255,-1)
            fk = max(5, rw//7) | 1                       # borda bem macia
            mask = cv2.blur(mask,(fk,fk))
            m = (mask.astype(np.float32)/255.0)[...,None]
            fr[y0:y1, x0:x1] = (blurred*m + roi*(1-m)).astype(np.uint8)
    ff.stdin.write(fr.tobytes())
    if i % 240 == 0: print(f"  {i}/{total}", flush=True)

cap.release(); ff.stdin.close(); ff.wait()
print("DONE ->", OUT, flush=True)
