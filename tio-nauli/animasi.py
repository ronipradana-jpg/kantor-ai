#!/usr/bin/env python3
"""Animasi hemat Tio & Nauli: gambar diam digerakkan kode, tanpa klip video AI.

  python3 tio-nauli/animasi.py cek   tio-nauli/episode/epNN.py 1.0 4.5 12 ...   -> lembar cek.png di folder kerja
  python3 tio-nauli/animasi.py jadi  tio-nauli/episode/epNN.py <hasil.mp4>      -> render penuh (26 dtk = sekitar 5-6 menit, 2 inti)

Berkas episode adalah Python biasa; contoh lengkap: episode/ep02.py. Isinya:
  DUR      : panjang video (detik), narasi + sekitar 1,5
  NARASI   : mp3 di folder episode/ ; MUSIK : mp3 di folder bahan/
  LATAR    : gambar 9:16. "latar-halaman.png" punya langit, matahari, awan, air, dan daun yang bergerak.
             Latar lain hanya diam (tanpa matahari); kamera harus tetap di y kanvas 700-2620.
  SPRITES  : nama -> (berkas png transparan, x0, x1, y0, y1, mata, skala, ayun). mata = [(x,y,rx,ry,sudut)] untuk
             berkedip ([] bila tidak). ayun = "lambai" (dua tangan), "tunjuk" (tangan kiri gambar), atau "".
             Telapak kaki harus 8 piksel di atas y1.
  TEKS     : [(mulai, selesai, "teks, \\N untuk baris baru")]
  sfx(add,tone) : efek suara sederhana
  sunpos(day)   : letak matahari di kanvas, day 0 = pagi, 1 = siang
  state(t) -> (day, k, tokoh, kamera)
     k      = panjang bayangan dibanding tinggi tokoh (0.13 siang, 1.25 pagi)
     tokoh  = [(nama, x, y_kaki, tinggi_lompat, gepeng, 1), ...]; kanvas 1080 x 3100, tanah y 1700-2700
     kamera = (x_tengah, y_tengah, zoom)
Fungsi bantu di dalam berkas episode: E(a,b,t) = 0..1 halus, hop(t,mulai,lama,tinggi), squash(t,[waktu]).
"""
import cv2,numpy as np,sys,subprocess,math,os,wave,types
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30
OFF,CH,CW=700,3100,1080
SINI=Path(__file__).resolve().parent;BAHAN=SINI/'bahan'
def cari(f):
    for d in(BAHAN,SINI/'episode'):
        if (d/f).exists():return d/f
    sys.exit(f'Berkas tidak ada: {f}')
# ---------- latar
def smooth(a,b,x):
    x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def build():
    bg=cv2.resize(cv2.imread(LATAR),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    # awan: pisahkan dari langit
    top=np.median(bg[:300],axis=1)            # warna langit per baris
    top=cv2.GaussianBlur(top[None],(0,0),12)[0] if 0 else np.stack([np.convolve(np.pad(top[:,i],15,'edge'),np.ones(31)/31,'valid') for i in range(3)],1)
    clouds=[]
    for x0,y0,x1,y1 in([(0,140,300,345),(740,130,1040,300)] if HALAMAN else []):
        p=bg[y0:y1,x0:x1];s=top[y0:min(y1,300)];
        if len(s)<y1-y0:s=np.vstack([s,np.repeat(s[-1:],y1-y0-len(s),0)])
        a=np.clip((p[...,2]-s[:,None,2]-10)/(235-s[:,None,2]),0,1)
        hh,ww=a.shape;yy,xx=np.mgrid[:hh,:ww]
        a*=smooth(0,45,xx)*smooth(0,25,ww-xx)*smooth(0,20,yy)*smooth(0,25,hh-yy)
        clouds.append((a.astype(np.float32),x0,y0))
        clean=np.repeat(s[:,None],ww,1);k=np.clip(cv2.GaussianBlur(cv2.dilate(a,np.ones((9,9))),(0,0),4)*2.2,0,1)[...,None]
        bg[y0:y1,x0:x1]=p*(1-k)+clean*k
    c=np.zeros((CH,CW,3),np.float32);c[OFF:OFF+1920]=bg
    t0=top[0];deep=t0*np.array([.93,.80,.62])
    f=(np.arange(OFF)/OFF)[:,None];c[:OFF]=(deep*(1-f)+t0*f)[:,None]
    n=CH-OFF-1920;ov=160;e=bg[::-1][40:40+n+ov,::-1];w=smooth(0,ov,np.arange(ov))[:,None,None];c[OFF+1920:]=e[ov:];c[OFF+1920-ov:OFF+1920]=c[OFF+1920-ov:OFF+1920]*(1-w)+e[:ov]*w
    return c,clouds
# ---------- tokoh
def spr(f,x0,x1,y0,y1,eyes=()):
    a=cv2.imread(str(cari(f)),-1).astype(np.float32);al=a[...,3:]/255
    o=np.dstack([a[...,:3]*al,a[...,3]])
    c=a.copy()
    if eyes:
        rgb=a[...,:3].astype(np.uint8);m=np.zeros(rgb.shape[:2],np.uint8)
        for x,y,rx,ry,an in eyes:cv2.ellipse(m,(x,y),(rx+4,ry+4),an,0,360,255,-1)
        rgb=cv2.inpaint(rgb,m,4,cv2.INPAINT_TELEA);rgb2=cv2.GaussianBlur(rgb,(0,0),4);rgb[m>0]=rgb2[m>0]
        for x,y,rx,ry,an in eyes:cv2.ellipse(rgb,(x*16,(y-1)*16),(rx*16,int(ry*.55*16)),an,8,172,(28,38,58),3,cv2.LINE_AA,4)
        c=np.dstack([rgb.astype(np.float32),a[...,3]])
    cb=np.dstack([c[...,:3]*al,a[...,3]])
    s=lambda q:cv2.copyMakeBorder(q[y0:y1,x0:x1],6,6,6,6,cv2.BORDER_CONSTANT)
    q=s(o);return dict(o=q,b=s(cb),h=y1-y0,uc=(x1-x0)/2+6,vf=y1-y0+6-8)
def E(a,b,x):
    x=min(max((x-a)/(b-a),0),1);return x*x*(3-2*x)
def hop(t,a,d,h):
    p=(t-a)/d;return 4*h*p*(1-p) if 0<p<1 else 0
def squash(t,ev):
    r=0
    for a in ev:
        if t>=a:r+=math.exp(-(t-a)*9)*math.cos((t-a)*26)
    return r
def langit():
    sk=np.zeros((CH,CW),np.float32)
    if not HALAMAN:return sk
    yy=np.zeros(CW)
    for x in range(CW):
        lum=cv2.blur(BG[OFF:OFF+520,x].mean(1)[:,None],(1,5))[:,0]
        pk=np.maximum.accumulate(lum);h=np.nonzero((lum<pk-14)&(np.arange(520)>60))[0];yy[x]=h[0] if len(h) else 520
    med=cv2.medianBlur(yy.astype(np.float32)[None],5)[0]
    return cv2.GaussianBlur((np.arange(CH)[:,None]<OFF+med[None]-3).astype(np.float32),(0,0),1.6)
def muat(path):
    global ep,LATAR,HALAMAN,BG,CL,sk,S,SC,AY
    ep=types.ModuleType('ep');ep.E,ep.hop,ep.squash,ep.math=E,hop,squash,math
    exec(compile(Path(path).read_text(),str(path),'exec'),ep.__dict__)
    HALAMAN=ep.LATAR=='latar-halaman.png';LATAR=str(cari(ep.LATAR))
    BG,CL=build();sk=langit()
    S={n:spr(*v[:6]) for n,v in ep.SPRITES.items()};SC={n:v[6] for n,v in ep.SPRITES.items()};AY={n:v[7] for n,v in ep.SPRITES.items()}
def draw(t):
    day,k,A,(cx,cy,z)=ep.state(t)
    cx=min(max(cx,W/2/z),CW-W/2/z)
    x0=cx-W/2/z;y0=min(cy-H/2/z,CH-H/z)
    xs=x0+np.arange(W,dtype=np.float32)/z;ys=y0+np.arange(H,dtype=np.float32)/z
    X,Y=np.meshgrid(xs,ys)
    # latar: pisang bergoyang, air berkilau
    mx=X.copy()
    base=OFF+900;wt=np.clip((base-Y)/500,0,1)**1.5*np.clip((330-X)/140,0,1)*(Y>OFF+390)
    if HALAMAN:mx+=wt*(9*math.sin(t*1.9)+4*math.sin(t*3.3+1))
    wa=((Y>OFF+800)&(Y<OFF+955)).astype(np.float32)*np.clip((720-X)/40,0,1)*np.clip((X-150)/40,0,1)
    if HALAMAN:mx+=wa*2.2*np.sin(Y*.35+t*4)
    im=cv2.remap(BG,mx,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    sky=cv2.remap(sk,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    m=1-day
    # langit pagi (hanya latar halaman yang punya topeng langit)
    q=np.clip((Y-(OFF-500))/900,0,1)[...,None]
    dawn=np.array([215,185,150],np.float32)*(1-q)+np.array([135,195,255],np.float32)*q
    s3=sky[...,None]
    mm=.82*m**1.4;im=im*(1-s3*mm)+dawn*s3*mm
    # matahari di belakang bukit
    sx,sy=ep.sunpos(day);d=np.sqrt((X-sx)**2+(Y-sy)**2)
    pul=1+.03*math.sin(t*3)
    R=78
    glow=np.exp(-d/(170*pul))*.75+np.exp(-d/430)*.35
    ang=np.arctan2(Y-sy,X-sx);ray=(np.cos(ang*12+t*.5)*.5+.5)**2*np.exp(-d/260)*.4*smooth(R,R+40,d)
    disc=1-smooth(R-1.5,R+1.5,d)
    vis=(sky*.92+.08)[...,None]
    col=np.array([90,200,255],np.float32)*m+np.array([150,235,255],np.float32)*day
    g=np.clip(glow+ray,0,1)[...,None]*vis
    im=im*(1-g)+col*g
    dd=(disc*sky)[...,None];im=im*(1-dd)+(np.array([120,225,255],np.float32)*m+np.array([170,245,255],np.float32)*day)*dd
    # awan
    for i,(a,ax,ay) in enumerate(CL):
        px=ax+(18*t if i==0 else -9*t)+(120*day if i==0 else 0);M=np.float32([[z,0,(px-x0)*z],[0,z,(ay+OFF-120*(i==0)-y0)*z]])
        aa=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)*sky
        im=im*(1-aa[...,None])+(np.array([225,232,255],np.float32)*m+255*day)*aa[...,None]
    # bayangan
    sh=np.zeros((H,W),np.float32)
    P=[]
    for i,(nm,fx,fy,j,sq,_) in enumerate(A):
        sp=S[nm];s=SC[nm];Hh=sp['h']*s
        br=.008*math.sin(t*3.1+i*2)
        syy=(1+br-.07*sq)*(1+.0004*j);sxx=1/syy
        ph=i*1.7
        bend=(13 if nm!='bebek' else 10)*math.sin(t*2.1+ph)
        if nm=='bebek':bend+=5*math.sin(t*7)
        P.append((nm,sp,s,Hh,syy,sxx,bend,fx,fy,j))
        skew=(fx-sx)*.00045*(1-day)
        D=Y-fy
        wd=1+.00038*np.maximum(D,0)
        h=(D/k-j)/syy
        U=sp['uc']+(X-fx-skew*D-bend*np.clip(h/Hh,0,1.2)**2)/(s*sxx*wd)
        V=sp['vf']-h/s
        a=cv2.remap(sp['o'][...,3],U.astype(np.float32),V.astype(np.float32),cv2.INTER_LINEAR,borderValue=0)/255
        a*=(D>-6)
        sh=np.maximum(sh,a)
        gr=1/(1+j/90)
        el=np.exp(-(((X-fx)/(sp['uc']*s*.62))**2+((Y-fy-2)/(16))**2)*1.3)*gr*(.55+.35*day)
        sh=np.maximum(sh,el)
    sh=cv2.GaussianBlur(sh,(0,0),2.6*z)
    st=(.52*m+.50*day)*sh[...,None]
    im=im*(1-st*np.array([.78,1,1.12],np.float32))
    # tokoh
    order=sorted(range(len(P)),key=lambda i:P[i][8])
    for i in order:
        nm,sp,s,Hh,syy,sxx,bend,fx,fy,j=P[i]
        h=(fy-j-Y)/syy
        U=sp['uc']+(X-fx-bend*np.clip(h/Hh,0,1.2)**2)/(s*sxx)
        V=sp['vf']-h/s
        if AY[nm]=='lambai':
            hw=95;o=np.abs(U-sp['uc'])
            V=V+8*math.sin(t*9)*smooth(hw,215,o)*np.where(U>sp['uc'],1,-1)*(V<300)
        if AY[nm]=='tunjuk':
            V=V+4*math.sin(t*5)*smooth(60,165,sp['uc']-U)*(V<260)
        ph=(t+i*1.37)%2.9
        q=sp['b'] if ph<.13 else sp['o']
        ys_=np.nonzero((h[:,0]>-30)&(h[:,0]<Hh*1.12))[0]
        if not len(ys_):continue
        a,b=ys_[0],ys_[-1]+1
        r=cv2.remap(q,U[a:b].astype(np.float32),V[a:b].astype(np.float32),cv2.INTER_CUBIC,borderValue=(0,0,0,0))
        al=np.clip(r[...,3:]/255,0,1)
        im[a:b]=im[a:b]*(1-al)+np.clip(r[...,:3],0,255)*al
    # cahaya
    im*=np.array([.80,.93,1.04],np.float32)*m+np.array([1,1.01,1.02],np.float32)*day
    # serbuk cahaya
    rs=np.random.RandomState(4)
    for i in range(16):
        px=(rs.rand()*W+t*(8+14*rs.rand()))%W;py=(rs.rand()*H-t*(10+16*rs.rand()))%H;rr=2+3*rs.rand();o=.25+.25*math.sin(t*2+i)
        xa,ya=int(px),int(py);w=int(rr*4)
        X1,X2,Y1,Y2=max(xa-w,0),min(xa+w,W),max(ya-w,0),min(ya+w,H)
        if X2>X1 and Y2>Y1:
            yy,xx=np.mgrid[Y1:Y2,X1:X2];gg=(np.exp(-((xx-px)**2+(yy-py)**2)/(rr*rr*2))*o)[...,None]
            im[Y1:Y2,X1:X2]=im[Y1:Y2,X1:X2]*(1-gg)+np.array([190,240,255])*gg
    return np.clip(im,0,255).astype(np.uint8)
ENC=['-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p']
def bagian(a):
    path,i0,i1,o=a;muat(path);tmp=o[:-4]+'_t.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for i in range(i0,i1):p.stdin.write(draw(i/FPS).tobytes())
    p.stdin.close()
    if p.wait():raise RuntimeError('ffmpeg gagal')
    os.rename(tmp,o);return o
def efek(o):
    sr=44100;N=int(ep.DUR*sr);x=np.zeros(N)
    def add(t,y,v):
        i=int(t*sr);y=y[:max(0,N-i)];x[i:i+len(y)]+=y*v
    def tone(f0,f1,d,dec,h=.25):
        n=int(d*sr);u=np.arange(n)/n;p=2*np.pi*np.cumsum(f0*(f1/f0)**u)/sr
        return (np.sin(p)+h*np.sin(2*p))*np.minimum(1,np.arange(n)/300)*np.exp(-u*dec)*np.minimum(1,(1-u)*12)
    ep.sfx(add,tone)
    with wave.open(o,'wb') as w:
        w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes())
def jadi(path,out):
    import tempfile
    muat(path);d=tempfile.mkdtemp();D=ep.DUR;n=round(D*FPS);c=os.cpu_count() or 2;m=c*2
    b=[round(n*i/m) for i in range(m+1)]
    with ProcessPoolExecutor(c) as ex:fs=list(ex.map(bagian,[(path,b[i],b[i+1],f'{d}/p{i:02d}.mp4') for i in range(m)]))
    Path(d+'/l.txt').write_text(''.join(f"file '{f}'\n" for f in fs))
    efek(d+'/sfx.wav')
    f=lambda x:f"0:{int(x//60):02d}:{x%60:05.2f}"
    ass=(SINI/'susun.py').read_text().split('ass = """')[1].split('"""')[0]
    for a,z,x in ep.TEKS:ass+=f"Dialogue: 0,{f(a)},{f(z)},K,,0,0,0,,{{\\fscx80\\fscy80\\t(0,140,\\fscx100\\fscy100)}}{x}\n"
    Path(d+'/c.ass').write_text(ass)
    kb=min(3000,int(9.0*8000/D)-170)
    fc=(f"[0:v]ass={d}/c.ass:fontsdir={BAHAN},fade=out:st={D-.3:.2f}:d=0.3[v];"
        "[1:a]loudnorm=I=-16:TP=-1.5,aresample=44100,aformat=channel_layouts=stereo,apad,asplit[n1][n2];"
        "[2:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.35[m];"
        "[m][n2]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=350[md];[3:a]aformat=channel_layouts=stereo[s];"
        f"[n1][md][s]amix=inputs=3:duration=shortest:normalize=0,alimiter=limit=0.9,afade=out:st={D-.7:.2f}:d=0.7[a]")
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/l.txt','-i',str(cari(ep.NARASI)),'-stream_loop','-1','-i',str(cari(ep.MUSIK)),'-i',d+'/sfx.wav','-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{D}','-c:v','libx264','-preset','medium','-b:v',f'{kb}k','-maxrate',f'{int(kb*1.15)}k','-bufsize',f'{kb*2}k','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
    mb=Path(out).stat().st_size/1e6;print(f'{out}: {D} dtk, {mb:.1f} MB')
    if mb>9.5:sys.exit('Terlalu besar untuk Chrome (batas 9,5 MB)')
if __name__=='__main__':
    if len(sys.argv)<4:sys.exit(__doc__)
    if sys.argv[1]=='cek':
        muat(sys.argv[2]);v=[cv2.resize(draw(float(t)),(400,711),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]
        while len(v)%5:v.append(np.zeros_like(v[0]))
        cv2.imwrite('cek.png',np.vstack([np.hstack(v[i:i+5]) for i in range(0,len(v),5)]));print('cek.png')
    elif sys.argv[1]=='jadi':jadi(sys.argv[2],sys.argv[3])
    else:sys.exit(__doc__)
