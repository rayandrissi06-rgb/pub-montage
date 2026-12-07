import sys, cv2, numpy as np, subprocess, json
det_src = sys.argv[1] if __name__ == "__main__" else None
W, H, S = 1728, 3072, 0.5          # detect on a half-size frame
det = cv2.FaceDetectorYN_create("work/models/yunet.onnx", "", (int(W*S), int(H*S)), 0.6, 0.3, 50)
def frame(t, src):
    p = subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",src,"-frames:v","1","-vf","scale=%d:%d"%(W*S,H*S),
                        "-f","image2pipe","-vcodec","bmp","-"],capture_output=True)
    return cv2.imdecode(np.frombuffer(p.stdout,np.uint8), cv2.IMREAD_COLOR)
def faces_at(t, src=None):
    im = frame(t, src or det_src); _, f = det.detect(im)
    if f is None: return None
    x,y,w,h = max(f, key=lambda r: r[2]*r[3])[:4] / S
    return (int(x+w/2), int(y+h/2), int(w), int(h))
if __name__ == "__main__":
    for spec in sys.argv[2:]:
        a, b = map(float, spec.split('-'))
        out = [(round(float(t),2), faces_at(t)) for t in np.linspace(a + 0.1, b - 0.1, 6)]
        print(spec, out, flush=True)
