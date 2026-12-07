import subprocess, sys
G = {
 "A_fade": "curves=all='0/0.02 0.25/0.20 0.5/0.47 0.75/0.74 1/0.93',eq=saturation=0.80,colorbalance=rs=0.02:bs=0.03:rh=0.03:bh=-0.02,vignette=PI/5",
 "B_moody": "curves=all='0/0 0.25/0.16 0.5/0.42 0.75/0.70 1/0.90',eq=saturation=0.72:contrast=1.05,colorbalance=rs=-0.01:bs=0.04:rh=0.04:gh=0.01:bh=-0.03,vignette=PI/4.5",
 "C_teal": "curves=all='0/0.03 0.3/0.24 0.6/0.56 1/0.92',eq=saturation=0.85,colorbalance=rs=-0.03:bs=0.05:rm=0.03:bm=-0.03:rh=0.05:bh=-0.04,vignette=PI/4.8",
 "D_dark": "curves=all='0/0 0.2/0.11 0.5/0.40 0.8/0.74 1/0.88',eq=saturation=0.62:contrast=1.08,colorbalance=rs=0.02:bs=0.02:rm=0.02:bm=-0.01:rh=0.03:bh=-0.02,vignette=PI/4.2",
}
src, crop, out = sys.argv[1], sys.argv[2], sys.argv[3]
names = ["orig"] + list(G)
fc = f"[0]split={len(names)}" + "".join(f"[s{i}]" for i in range(len(names))) + ";"
for i, n in enumerate(names):
    g = "" if n == "orig" else G[n] + ","
    fc += f"[s{i}]{g}{crop},scale=540:405[v{i}];"
fc += "[1]trim=start=10:duration=0.1,setpts=PTS-STARTPTS,crop=720:540:0:370,scale=540:405[r5];[2]trim=start=20:duration=0.1,setpts=PTS-STARTPTS,crop=720:540:0:370,scale=540:405[r2];"
fc += "".join(f"[v{i}]" for i in range(len(names))) + "[r5][r2]xstack=inputs=7:layout=0_0|540_0|1080_0|0_405|540_405|1080_405|0_810[out]"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-i","../../analyse/ref/R5.mp4","-i","../../analyse/ref/R2.mp4","-filter_complex",fc,"-map","[out]","-frames:v","1",out],check=True)
print(out, "order:", names + ["R5", "R2"])
