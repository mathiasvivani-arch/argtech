import subprocess,sys
sys.path.insert(0,'.')
from segs import SEGS
TM="zscale=w=1620:h=2880,zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=contrast=1.05:brightness=0.01:saturation=1.06,colorbalance=rm=0.025:gm=0.005:bm=-0.025"
ONLY=[int(x) for x in sys.argv[1:]]
for n,(c,a,b) in enumerate(SEGS):
    if ONLY and n not in ONLY: continue
    D=b-a; N=round(D*30)
    z0,z1=(1.0,1.04) if n%2==0 else (1.02,1.06)
    z=f"({z0}+({z1-z0})*on/{N})"+("*(1+0.10*pow(max(0,1-on/8),2))" if n in (2,4,5,7) else "")
    vf=f"fps=30,{TM},zoompan=z='{z}':x='(iw-iw/zoom)*0.5':y='(ih-ih/zoom)*0.30':d=1:s=1080x1920:fps=30,setsar=1"
    af=f"afade=t=in:d=0.015,afade=t=out:st={D-0.02:.3f}:d=0.02"
    cmd=["ffmpeg","-v","error","-y","-ss",str(a),"-i",f"dl/{c}.MOV","-t",f"{D:.3f}","-vf",vf,"-af",af,"-ar","48000","-ac","2",
         "-c:v","libx264","-preset","medium","-crf","14","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
         "-c:a","pcm_s16le","-frames:v",str(N),f"work/seg/s{n:02d}.mov"]
    subprocess.run(cmd,check=True); print(n,"ok",flush=True)
