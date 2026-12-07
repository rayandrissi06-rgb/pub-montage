import sys, cv2, numpy as np, subprocess, json
det_src = sys.argv[1] if __name__ == "__main__" else None
W, H, S = 1728, 3072, 0.5          # detect on a half-size frame
det = cv2.FaceDetectorYN_create("work/models/yunet.onnx", "", (int(W*S), int(H*S)), 0.6, 0.3, 50)
_dims = {}
def _wh(src):
    """dimensions du rush (vertical 1728×3072 ou paysage 3840×2160)"""
    if src not in _dims:                 # image décodée : rotation iPhone (±90°) appliquée par ffmpeg -> largeur et hauteur échangées
        r = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height:stream_side_data=rotation","-of","json",src],capture_output=True,text=True)
        st = json.loads(r.stdout)["streams"][0]; w, h = int(st["width"]), int(st["height"])
        rot = next((int(d["rotation"]) for d in st.get("side_data_list", []) if "rotation" in d), 0)
        _dims[src] = (h, w) if abs(rot) % 180 == 90 else (w, h)
    return _dims[src]
def _s(src):
    """réduction pour la détection : moitié pour les rushes 4K, pleine taille pour une copie basse définition (.LRF 720×1280)"""
    return S if _wh(src)[0] >= 1500 else 1.0
def frame(t, src):
    w_, h_ = _wh(src); s_ = _s(src); det.setInputSize((int(w_*s_), int(h_*s_)))
    p = subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-i",src,"-frames:v","1","-vf","scale=%d:%d"%(w_*s_,h_*s_),
                        "-f","image2pipe","-vcodec","bmp","-"],capture_output=True)
    return cv2.imdecode(np.frombuffer(p.stdout,np.uint8), cv2.IMREAD_COLOR)
def faces_at(t, src=None):
    im = frame(t, src or det_src); _, f = det.detect(im)
    if f is None: return None
    x,y,w,h = max(f, key=lambda r: r[2]*r[3])[:4] / _s(src or det_src)
    return (int(x+w/2), int(y+h/2), int(w), int(h))
if __name__ == "__main__":
    for spec in sys.argv[2:]:
        a, b = map(float, spec.split('-'))
        out = [(round(float(t),2), faces_at(t)) for t in np.linspace(a + 0.1, b - 0.1, 6)]
        print(spec, out, flush=True)
def yeux_at(t, src=None):
    """(x, y) du MILIEU DES YEUX (repères YuNet) du plus grand visage, et la hauteur du visage — pour caler les yeux au 1er tiers
       (règle du 08/11, tous projets : « ses yeux doivent être à peu près au premier tiers du haut »)"""
    s = src or det_src; im = frame(t, s); _, f = det.detect(im)
    if f is None: return None
    r = max(f, key=lambda r: r[2]*r[3]) / _s(s)
    return (float((r[4] + r[6]) / 2), float((r[5] + r[7]) / 2), float(r[3]), float(r[1]))   # x yeux, y yeux, hauteur et haut du visage
