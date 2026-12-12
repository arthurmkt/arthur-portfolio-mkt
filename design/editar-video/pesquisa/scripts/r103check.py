import subprocess, sys, json, numpy as np
# usage: python r103check.py input.mp4 [max_frames] ; assumes limited-range BT.709 Y'CbCr source, analysed at 10-bit
src = sys.argv[1]; nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 50
p = subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","json",src],capture_output=True,text=True)
w = json.loads(p.stdout)["streams"][0]["width"]; h = json.loads(p.stdout)["streams"][0]["height"]
raw = subprocess.run(["ffmpeg","-v","error","-i",src,"-frames:v",str(nmax),"-vf","scale=out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv444p10le","-f","rawvideo","-"],capture_output=True).stdout
fs = w*h*3*2; n = len(raw)//fs
hk = np.array([1,2,3,4,3,2,1])/16.0; vk = np.array([1,2,1])/4.0
def filt(a):
    a = np.apply_along_axis(lambda r: np.convolve(r,hk,mode="same"),1,a)
    return np.apply_along_axis(lambda c: np.convolve(c,vk,mode="same"),0,a)
worst = 0.0; worst_frame = -1
for i in range(n):
    f = np.frombuffer(raw[i*fs:(i+1)*fs],dtype="<u2").reshape(3,h,w).astype(np.float64)
    Y = (f[0]-64)/876; Cb = (f[1]-512)/896; Cr = (f[2]-512)/896
    R = Y + 1.5748*Cr; B = Y + 1.8556*Cb; G = (Y - 0.2126*R - 0.0722*B)/0.7152
    bad = np.zeros((h,w),bool)
    for comp in (Y,R,G,B):
        c = filt(comp)[2:-2,4:-4]  # drop filter edge pixels
        bad[2:-2,4:-4] |= (c < -0.05) | (c > 1.05)   # EBU R103 Preferred Min/Max = 20..984 (10-bit) ~ -5%..+105%
    frac = bad.mean()
    if frac > worst: worst, worst_frame = frac, i
print(json.dumps({"frames":n,"worst_out_of_gamut_fraction":round(float(worst),5),"worst_frame":worst_frame,"r103_flag":bool(worst>0.01)}))
