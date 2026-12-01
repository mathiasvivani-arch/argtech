import subprocess
END=40.767
SUBS=[(0.00,0.85,"Es diciembre"),(0.85,1.42,"y estos son"),(3.18,4.02,"en estas fiestas."),
(4.08,4.85,"El primero es"),(4.85,5.55,"el *iPhone 13*."),
(5.58,6.40,"Aunque te sorprenda,"),(6.40,6.90,"porque lleva"),(6.90,7.46,"mucho tiempo"),(7.46,8.10,"en el mercado,"),
(8.44,9.00,"es un equipo"),(9.00,9.96,"que tiene muy buen"),(9.96,10.62,"rendimiento"),(10.65,11.70,"y es muy bueno"),
(12.92,13.48,"Si querés comprarte"),(13.48,14.06,"un celu"),(14.06,14.72,"y olvidarte"),(14.72,15.82,"de cambiarlo por años,"),
(15.90,16.80,"el segundo iPhone"),(16.80,17.92,"es el *15 Pro*."),
(17.95,18.92,"Tiene funciones premium"),(18.92,19.42,"de sobra"),(19.42,19.70,"y una"),
(21.40,22.08,"Además, cuenta con"),(22.08,23.08,"un valor mucho menor"),(23.08,23.62,"que el 16"),(23.62,24.58,"y es muy parecido."),
(26.05,27.32,"*iPhone 14 Pro*."),(27.35,28.03,"Sin dudas"),(28.03,28.87,"es el mejor equipo"),(28.87,29.45,"que sacó Apple,"),
(29.45,30.15,"porque es el más"),(30.15,31.08,"equilibrado de todos."),
(31.11,31.80,"Tiene una cámara"),(31.80,33.10,"de *48 megapíxeles*"),(33.10,33.74,"y una pantalla"),(33.74,34.86,"de *120 Hz*."),
(34.90,35.78,"Si estás interesado"),(35.78,36.58,"o interesada"),(36.58,37.18,"en alguno de estos"),(37.18,37.90,"3 equipos"),(37.90,39.10,"o en algún otro,")]
# titles: (start,end,[(t,word)...], lines split marker '/')
TITLES=[(1.40,3.15,[(1.44,"Los"),(1.70,"3"),(1.86,"mejores"),(2.16,"iPhone"),(2.40,"/para"),(2.66,"regalar")]),
        (24.62,26.02,[(24.66,"Lo"),(24.86,"mejor"),(25.12,"/para"),(25.30,"el"),(25.44,"final")])]
BIG=[(11.72,12.90,"Calidad\\Nprecio",118),(19.70,21.36,"Batería\\Ntodo el día",112),(39.20,END,"Escribime",140)]
def ts(t):
    t=max(0,t);h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
def rich(txt,base_fs=54,color=True):
    out="";bold=False
    for i,p in enumerate(txt.split("*")):
        if i%2: out+="{\\fnInter\\b1\\fs58"+("\\1c&H4EC1F2&" if color else "")+"}"+p+"{\\fnInter SemiBold\\b0\\fs54"+("\\1c&HFFFFFF&" if color else "")+"}"
        else: out+=p
    return out
L=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","WrapStyle: 2","ScaledBorderAndShadow: yes","",
"[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: Sub,Inter SemiBold,54,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,60,60,0,1",
"Style: Big,Jost,110,&H00FFFFFF,&H00FFFFFF,&H90000000,&H00000000,1,0,0,0,100,100,0,0,1,1.5,0,5,60,60,0,1",
"","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
def shadowed(st,en,style,pos,text,blur=6,off=3,alpha="70",shtext=None):
    L.append(f"Dialogue: 0,{ts(st)},{ts(en)},{style},,0,0,0,,{{\\pos({pos[0]},{pos[1]+off})\\1c&H000000&\\1a&H{alpha}&\\blur{blur}}}{shtext if shtext is not None else text}")
    L.append(f"Dialogue: 1,{ts(st)},{ts(en)},{style},,0,0,0,,{{\\pos({pos[0]},{pos[1]})}}{text}")
for st,en,t in SUBS: shadowed(st,en,"Sub",(540,1190),rich(t),shtext=rich(t,color=False))
for st,en,fs_ in [(b[0],b[1],b[3]) for b in BIG]:
    pass
def uline(st,en,y,w):
    L.append(f"Dialogue: 2,{ts(st)},{ts(en)},Big,,0,0,0,,{{\\an5\\pos(540,{y})\\bord0\\1c&HFFFFFF&\\fscx0\\t(0,260,\\fscx100)\\p1}}m 0 0 l {w} 0 l {w} 5 l 0 5{{\\p0}}")
ULB={"Calidad\\Nprecio":(1295,380),"Batería\\Ntodo el día":(1290,560),"Escribime":(1235,560)}
for st,en,t,fs in BIG:
    y,w=ULB[t]; uline(st+0.12,en,y,w)
for st,en,t,fs in BIG:
    shadowed(st,en,"Big",(540,1150),f"{{\\fs{fs}\\fad(90,0)}}"+t,blur=10,off=5,alpha="50")
for st,en,words in TITLES:
    txt=""
    for (t,w) in words:
        nl=w.startswith("/"); w=w.lstrip("/")
        ms=int((t-st)*1000)
        txt+=("\\N" if nl else ("" if not txt else " "))+f"{{\\alpha&HFF&\\t({ms},{ms+140},\\alpha&H00&)}}{w}"
    # shadow layer uses \1a via \t too; keep simple: shadow with same reveal but black
    sh=txt.replace("\\alpha&HFF&","\\1c&H000000&\\alpha&HFF&").replace("\\alpha&H00&","\\alpha&H60&")
    L.append(f"Dialogue: 0,{ts(st)},{ts(en)},Big,,0,0,0,,{{\\fs104\\pos(540,965)\\blur10}}"+sh)
    L.append(f"Dialogue: 1,{ts(st)},{ts(en)},Big,,0,0,0,,{{\\fs104\\pos(540,960)}}"+txt)
    uline(words[-1][0]+0.15,en,1092,600)
open("work/subs.ass","w").write("\n".join(L)+"\n")
# --- SFX (synthetic, subtle)
def sfx(name,expr_cmd):
    subprocess.run(["ffmpeg","-v","error","-y"]+expr_cmd+["-ar","48000","-ac","2",f"work/sfx_{name}.wav"],check=True)
sfx("thump",["-f","lavfi","-i","aevalsrc='0.8*sin(2*PI*(150-90*t)*t)*exp(-9*t)+0.35*sin(2*PI*(420-300*t)*t)*exp(-30*t)':d=0.6"])
sfx("whoosh",["-f","lavfi","-i","anoisesrc=d=0.45:c=pink:a=0.5","-af","bandpass=f=1800:w=1600,afade=t=in:d=0.25,afade=t=out:st=0.25:d=0.2"])
sfx("click",["-f","lavfi","-i","aevalsrc='0.8*sin(2*PI*2200*t)*exp(-90*t)':d=0.08"])
sfx("pop",["-f","lavfi","-i","aevalsrc='0.8*sin(2*PI*(650-2500*t)*t)*exp(-28*t)':d=0.15"])
sfx("bell",["-f","lavfi","-i","aevalsrc='0.5*(sin(2*PI*1318*t)+0.5*sin(2*PI*2636*t)+0.25*sin(2*PI*3954*t))*exp(-4*t)':d=1.2"])
EV=[(1.40,"whoosh",-13),(1.44,"thump",-11),(4.98,"click",-14),(11.70,"pop",-12),(12.70,"whoosh",-14),(17.24,"click",-14),(19.70,"thump",-11),(24.50,"whoosh",-13),(26.08,"click",-14),(31.85,"pop",-12),(34.04,"click",-14),(39.18,"bell",-13),(40.70,"whoosh",-16)]
inputs=[];fil=[]
for i,(t,n,db) in enumerate(EV):
    inputs+=["-i",f"work/sfx_{n}.wav"]
    fil.append(f"[{i+1}:a]volume={db}dB,adelay={int(t*1000)}|{int(t*1000)}[s{i}]")
DUCK="+".join(f"between(t,{t-0.03:.2f},{t+0.22:.2f})" for t,_,_ in EV)
voice=f"[0:a]apad=pad_dur=2.1,highpass=f=80,afftdn=nf=-30,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=120,loudnorm=I=-15.6:TP=-1.5:LRA=7,aresample=48000,volume='if({DUCK},0.72,1)':eval=frame[v]"
mix="[v]"+"".join(f"[s{i}]" for i in range(len(EV)))+f"amix=inputs={len(EV)+1}:normalize=0:duration=longest,alimiter=limit=0.89[a]"
subprocess.run(["ffmpeg","-v","error","-y","-i","work/base.mov"]+inputs+["-filter_complex",";".join([voice]+fil+[mix]),"-map","[a]","-c:a","pcm_s16le","work/mix.wav"],check=True)
# --- video
en="+".join(f"between(t,{a},{b})" for a,b,_ in TITLES)
FL=[12.833,24.567]; BR=(31.817,33.067)
fl="".join(f"color=white:s=1080x1920:r=30:d=0.3,format=rgba,colorchannelmixer=aa=0.55,fade=t=in:st=0:d=0.05:alpha=1,fade=t=out:st=0.06:d=0.24:alpha=1,setpts=PTS+{t}/TB[f{i}];" for i,t in enumerate(FL))
br=f"[2:v]setpts=PTS-STARTPTS+{BR[0]}/TB[br];"
vf=(fl+br+f"[0:v]tpad=stop_mode=clone:stop_duration=2.0,split[a][b];[b]gblur=sigma=28,eq=brightness=-0.22:saturation=0.8[bl];[a][bl]overlay=enable='{en}'[t0];"
    f"[t0][br]overlay=eof_action=pass:enable='between(t,{BR[0]},{BR[1]})'[t1];"
    f"[t1][f0]overlay=eof_action=pass[t2];[t2][f1]overlay=eof_action=pass,"
    f"ass=work/subs.ass:fontsdir=fonts/use,split[p][q];[q]gblur=sigma=18,eq=brightness=-0.30:saturation=0.85[qb];[p][qb]overlay=enable='gte(t,{END})'[r];"
    f"[3:v]scale=600:-1,format=rgba,fade=t=in:st=0:d=0.35:alpha=1,setpts=PTS+{END+0.03}/TB[lg];[r][lg]overlay=(W-w)/2:(H-h)/2-60:eof_action=pass,format=yuv420p[vo]")
subprocess.run(["ffmpeg","-v","error","-y","-i","work/base.mov","-i","work/mix.wav","-i","work/broll_own.mov","-loop","1","-framerate","30","-t","2.0","-i","work/logo.png","-filter_complex",vf,"-map","[vo]","-map","1:a",
 "-c:v","libx264","-preset","slow","-crf","18","-profile:v","high","-r","30","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
 "-c:a","aac","-b:a","192k","-movflags","+faststart","-t",f"{END+2.0:.3f}","work/znor_3_mejores_iphone_v4_sin_musica.mp4"],check=True)
print("done")
