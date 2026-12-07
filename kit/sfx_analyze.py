import json, glob, os, subprocess, numpy as np
db = json.load(open("work/web/mixkit_sfx.json"))
SR = 48000
def load(p):
    r = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True)
    return np.frombuffer(r.stdout, np.float32)
out = {}
for p in sorted(glob.glob("kit/sfx_lib/mixkit_*.wav")):
    i = p.split("_")[-1][:-4]; x = load(p)
    n = int(0.01 * SR); m = len(x) // n
    e = 20 * np.log10(np.sqrt((x[:m*n].reshape(m, n) ** 2).mean(1)) + 1e-9)
    pk = e.max(); onset = np.argmax(e > pk - 30) * 0.01; peak = np.argmax(e) * 0.01
    tail = (len(e) - np.argmax(e[::-1] > pk - 40)) * 0.01
    X = np.abs(np.fft.rfft(x[: SR * 2])); f = np.fft.rfftfreq(len(x[: SR * 2]), 1 / SR)
    cent = float((X * f).sum() / (X.sum() + 1e-9))
    out[i] = dict(title=db.get(i, {}).get("title", "?"), dur=round(len(x) / SR, 2), onset=round(onset, 2), peak=round(peak, 2),
                  end=round(tail, 2), centroid=int(cent), peak_db=round(float(20*np.log10(np.abs(x).max()+1e-9)), 1))
    print(f'{i:>5} {out[i]["title"][:38]:38} dur {out[i]["dur"]:5} onset {out[i]["onset"]:5} pic {out[i]["peak"]:5} fin {out[i]["end"]:5} centr {out[i]["centroid"]:5}Hz')
json.dump(out, open("kit/sfx_lib/analysis.json", "w"), ensure_ascii=False, indent=0)
