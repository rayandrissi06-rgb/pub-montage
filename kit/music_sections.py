"""Structure d'un morceau (pour le caler sur le temps fort d'une pub) : énergie totale / basses / aigus toutes les 0,5 s, tempo,
   et les « entrées de section » (là où la rythmique entre ou revient).   usage: music_sections.py <fichier> [...]"""
import sys, subprocess, numpy as np
SR = 22050
for p in sys.argv[1:]:
    r = subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True)
    x = np.frombuffer(r.stdout, np.float32).astype(np.float64)
    n = SR // 2; m = len(x) // n                              # fenêtres de 0,5 s exactes
    X = np.abs(np.fft.rfft(x[:m*n].reshape(m, n) * np.hanning(n), axis=1)); f = np.fft.rfftfreq(n, 1/SR)
    def band(lo, hi):
        e = 20*np.log10(np.sqrt((X[:, (f >= lo) & (f < hi)]**2).sum(1)) + 1e-9); return e - e.max()
    tot, low, hi = band(0, 11025), band(20, 150), band(4000, 11025)
    # tempo
    hop = 512; fr = 1 + (len(x) - 2048)//hop; idx = np.arange(2048)[None,:] + hop*np.arange(fr)[:,None]
    S2 = np.abs(np.fft.rfft(x[idx]*np.hanning(2048), axis=1)); flux = np.maximum(np.diff(np.log1p(S2*10), axis=0), 0).sum(1)
    flux = (flux - flux.mean())/(flux.std()+1e-9); ac = np.correlate(flux, flux, "full")[len(flux)-1:]; lags = np.arange(1, len(ac))
    bpm = 60*(SR/hop)/lags; msk = (bpm >= 60) & (bpm <= 180); tempo = bpm[msk][np.argmax(ac[1:][msk])]
    print(f"\n== {p.split('/')[-1]}  {len(x)/SR:.1f}s  tempo≈{tempo:.1f} (mesure 4/4 ≈ {240/tempo:.2f}s)")
    for r0 in range(0, m, 20):
        print(f"{r0/2:5.0f}s tot " + " ".join(f"{e:3.0f}" for e in tot[r0:r0+20:2]) + "  | basses " + " ".join(f"{e:3.0f}" for e in low[r0:r0+20:2]) + "  | aigus " + " ".join(f"{e:3.0f}" for e in hi[r0:r0+20:2]))
    J = sorted(((low[i:i+4].mean()-low[i-4:i].mean()) + (hi[i:i+4].mean()-hi[i-4:i].mean()), i/2) for i in range(4, m-4))[::-1]
    sel = []
    for j in J:
        if all(abs(j[1]-s[1]) > 5 for s in sel): sel.append(j)
        if len(sel) == 7: break
    print("entrées de section (gain basses+aigus dB @ s):", ", ".join(f"{a:+.0f}@{t:.1f}" for a, t in sorted(sel, key=lambda z: z[1])))
