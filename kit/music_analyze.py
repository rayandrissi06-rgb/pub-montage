"""Analyse objective des morceaux : tempo, régularité du beat, énergie par section, place laissée à la voix."""
import json, glob, subprocess, numpy as np
db = json.load(open("work/web/mixkit_music.json")); SR = 22050; HOP = 512
def load(p):
    r = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True)
    return np.frombuffer(r.stdout, np.float32)
def stft_mag(x, n=2048):
    w = np.hanning(n); fr = 1 + (len(x) - n) // HOP
    idx = np.arange(n)[None, :] + HOP * np.arange(fr)[:, None]
    return np.abs(np.fft.rfft(x[idx] * w, axis=1))
res = {}
for p in sorted(glob.glob("kit/music_lib/mixkit_*.mp3")):
    i = p.split("_")[-1][:-4]; x = load(p); S = stft_mag(x); f = np.fft.rfftfreq(2048, 1 / SR)
    logS = np.log1p(S * 10)
    flux = np.maximum(np.diff(logS, axis=0), 0).sum(1); flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fps = SR / HOP
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]; ac /= ac[0]
    lags = np.arange(len(ac)); bpm = 60 * fps / np.maximum(lags, 1)
    m = (bpm >= 70) & (bpm <= 160); k = lags[m][np.argmax(ac[m])]; tempo = 60 * fps / k; beat_str = float(ac[k])
    # énergie par fenêtre de 2 s
    rms = np.sqrt((S ** 2).sum(1)); win = int(2 * fps); E = 20 * np.log10(np.array([rms[j:j + win].mean() for j in range(0, len(rms) - win, win)]) + 1e-9)
    E -= E.max()
    voice_band = S[:, (f > 300) & (f < 3500)].sum(1).mean() / (S.sum(1).mean() + 1e-9)
    low = S[:, f < 150].sum(1).mean() / (S.sum(1).mean() + 1e-9)
    # première fenêtre où l'énergie atteint -4 dB du max (le "plein régime")
    full = next((j * 2 for j, e in enumerate(E) if e > -4), None)
    res[i] = dict(title=db[i]["title"], artist=db[i]["artist"], dur=round(len(x) / SR, 1), tempo=round(tempo, 1), beat=round(beat_str, 2),
                  voice_band=round(float(voice_band), 2), low=round(float(low), 2), full_at=full, energy=[round(float(e), 1) for e in E])
    print(f'{i:>5} {db[i]["title"][:26]:26} {res[i]["dur"]:6}s  {res[i]["tempo"]:6} bpm  beat {res[i]["beat"]:4}  médiums {res[i]["voice_band"]:4}  basses {res[i]["low"]:4}  plein à {full}s')
    print("        énergie/2s:", " ".join(f"{e:.0f}" for e in E[:40]))
json.dump(res, open("kit/music_lib/analysis.json", "w"), ensure_ascii=False, indent=0)
