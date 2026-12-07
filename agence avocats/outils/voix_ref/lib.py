import numpy as np, subprocess
from scipy.signal import stft
J="/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/agence avocats"
REF5=f"{J}/ref/ScaleLabs_Pub5_DeuxPhotos_V4.mp4"; REF7=f"{J}/ref/ScaleLabs_Pub7_TroisCategories_V4.mp4"
MIC=f"{J}/travail/voix/micro_cale.wav"
def rd(p, sr=48000, ss=None, t=None):
    cmd=["ffmpeg","-v","error"]+(["-ss",str(ss)] if ss is not None else [])+(["-t",str(t)] if t else [])+["-i",p,"-ac","1","-ar",str(sr),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).copy()
def mel_fb(sr,n_fft,n=64,fmin=60,fmax=16000):
    hz2m=lambda f:2595*np.log10(1+f/700); m2hz=lambda m:700*(10**(m/2595)-1)
    pts=m2hz(np.linspace(hz2m(fmin),hz2m(fmax),n+2)); f=np.linspace(0,sr/2,n_fft//2+1); fb=np.zeros((n,len(f)))
    for i in range(n):
        a,b,c=pts[i],pts[i+1],pts[i+2]; fb[i]=np.clip(np.minimum((f-a)/(b-a),(c-f)/(c-b)),0,None)
    return fb
def spec(x,sr=48000,n_fft=2048,hop=480):
    f,t,Z=stft(x,sr,nperseg=n_fft,noverlap=n_fft-hop,boundary=None,padded=False); return f,np.abs(Z)**2
def dtw(A,B):
    # A: (n,d), B:(m,d) cosine distance
    An=A/np.linalg.norm(A,axis=1,keepdims=True); Bn=B/np.linalg.norm(B,axis=1,keepdims=True)
    C=1-An@Bn.T; n,m=C.shape; D=np.full((n+1,m+1),np.inf); D[0,0]=0
    for i in range(1,n+1):
        Di=D[i]; Dp=D[i-1]; c=C[i-1]
        # vectorized along j not trivial; do loop
        for j in range(1,m+1):
            Di[j]=c[j-1]+min(Dp[j-1],Dp[j],Di[j-1])
    i,j=n,m; path=[]
    while i>0 and j>0:
        path.append((i-1,j-1)); k=np.argmin([D[i-1,j-1],D[i-1,j],D[i,j-1]])
        if k==0:i,j=i-1,j-1
        elif k==1:i-=1
        else:j-=1
    return path[::-1]
