import math, random, subprocess, colorsys
from PIL import Image,ImageDraw,ImageFont
import numpy as np
W,H=1280,720
FPS=30; DURATION=24
PRIMES=[7,17,19,23,29,47,59,61,97,109,113,131,149,167,179,181,193,223,229,233]
def reptend(p):
    r=1; a=[];d=[]
    for i in range(p-1):
        a.append(r);d.append((10*r)//p);r=(10*r)%p
    assert r==1 and len(set(a))==p-1
    k=(p-1)//2
    assert all(a[i]+a[(i+k)%(p-1)]==p and d[i]+d[(i+k)%(p-1)]==9 for i in range(p-1))
    return a,d
seq={p:reptend(p) for p in PRIMES}
def xyz(u,v,R=1.65,a=.64):return ((R+a*math.cos(v))*math.cos(u),(R+a*math.cos(v))*math.sin(u),a*math.sin(v))
def proj(q,center=(400,340),s=137,rot=0):
    x,y,z=q; c=math.cos(rot); k=math.sin(rot);x,y=c*x-k*y,k*x+c*y
    return (center[0]+s*(.866*x-.5*y),center[1]+s*(.25*x+.433*y-.866*z))
for p,(r,d) in seq.items():
    L=p-1
    q=[xyz(2*math.pi*i/L,2*math.pi*n/p) for i,n in enumerate(r)]
    assert max(math.dist(q[i],tuple(-j for j in q[(i+L//2)%L])) for i in range(L))<1e-12
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BF='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False):return ImageFont.truetype(BF if b else F,n)
fonts={n:ft(n) for n in (13,15,16,17,18,19,20,21,22,23,24,26,29,32,36,40,46,52)}
bold={n:ft(n,True) for n in (15,16,17,18,20,21,22,23,24,26,30,32,36,40,46,52)}
BG=(7,15,31); INK=(231,242,253); MUT=(152,181,207); CY=(100,231,243); VI=(192,139,255); GL=(245,207,139)
arr=np.zeros((H,W,3),dtype='uint8')
yy,xx=np.mgrid[:H,:W]
g=np.exp(-(((xx-360)/650)**2+((yy-350)/420)**2))
for i,(b,v) in enumerate([(6,12),(12,20),(25,37)]):arr[:,:,i]=b+g*v
base=Image.fromarray(arr)
d=ImageDraw.Draw(base)
for x in range(24,W,40):
    for y in range(122,640,40):d.point((x,y),fill=(39,57,85))
d.line((32,105,1248,105),fill=(49,83,110))
d.line((32,646,1248,646),fill=(49,83,110))
def text(d,x,y,t,n=18,c=INK,b=False,anchor=None):d.text((x,y),t,font=(bold if b else fonts)[n],fill=c,anchor=anchor)
def box(d,x,y,w,h):d.rounded_rectangle((x,y,x+w,y+h),radius=14,fill=(9,22,42),outline=(46,84,111),width=1)
def header(d,title,tag):
    text(d,36,18,'FULL-REPTEND FIELD STUDY  /  142857 ∞',15,CY,True)
    text(d,36,47,title,36,INK,True)
    text(d,1243,29,tag,15,GL,False,'ra')
def footer(d,t,caption):
    text(d,36,657,caption,16,MUT)
    text(d,1242,657,f'{t:04.1f} s  /  24 s',16,MUT,False,'ra')
    d.rounded_rectangle((36,687,1244,694),radius=3,fill=(26,51,78))
    d.rounded_rectangle((36,687,36+1208*t/DURATION,694),radius=3,fill=CY)
def line(d,pts,color,width=1):d.line(pts,fill=color,width=width,joint='curve')
def dot(d,x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),fill=c)
def wire(d,c,scale,rot,field=False,polarity=1):
    for j in range(11):
        v=j*2*math.pi/11; q=[proj(xyz(2*math.pi*i/96,v),c,scale,rot) for i in range(97)]
        line(d,q,(53,101,154) if not field else (64,129,160))
    for j in range(24):
        u=j*2*math.pi/24; q=[proj(xyz(u,2*math.pi*i/48),c,scale,rot) for i in range(49)]
        line(d,q,(47,68,108))
def frame(t):
    im=base.copy();d=ImageDraw.Draw(im)
    if t<8:
        header(d,'One cycle. Two complementary halves.','EXACT MODULAR GEOMETRY')
        p=17; rr,dd=seq[p]; L=p-1; k=L//2
        phase=(t/8)*L;i=int(phase)%L;j=(i+k)%L
        center=(400,360); scale=137;rot=t*.20
        wire(d,center,scale,rot)
        q=[proj(xyz(2*math.pi*n/L,2*math.pi*r/p),center,scale,rot) for n,r in enumerate(rr)]
        for n,(x,y) in enumerate(q):
            dot(d,x,y,4,VI if n<k else CY)
        line(d,[q[i],q[j]],(216,235,255),2)
        for n,c in [(i,VI),(j,CY)]:
            x,y=q[n];d.ellipse((x-13,y-13,x+13,y+13),outline=c,width=2);dot(d,x,y,7,c)
        dot(d,*center,3,INK)
        box(d,770,145,475,447)
        text(d,794,166,'17  /  16-state reptend',26,INK,True)
        text(d,794,209,'0588235294117647',26,CY)
        text(d,794,248,'Opposite states',17,MUT)
        text(d,800,279,str(dd[i]),52,VI,True);text(d,978,279,str(dd[j]),52,CY,True)
        text(d,801,343,f'Remainder {rr[i]}',17,VI);text(d,980,343,f'Remainder {rr[j]}',17,CY)
        text(d,794,391,f'{dd[i]} + {dd[j]} = 9',29,INK)
        text(d,794,435,f'{rr[i]} + {rr[j]} = 17',26,INK)
        text(d,794,483,'X(i + 8) = −X(i)',26,GL)
        text(d,794,535,'Exact inversion through the center',16,MUT)
        footer(d,t,'Toroidal coordinates are defined by phase index and modular remainder.')
    elif t<16:
        header(d,'Twenty exact complementary signals.','NORMALIZED CYCLES · NOT MEASURED WAVES')
        f=(t-8)/8; head=f%1
        for n,p in enumerate(PRIMES):
            col=n%4;row=n//4;x=34+col*306;y=126+row*100
            box(d,x,y,294,91)
            rr,dd=seq[p];L=p-1
            text(d,x+11,y+7,str(p),21,CY,True)
            text(d,x+284,y+10,f'L = {L}',15,MUT,False,'ra')
            start=x+11;w=272;mid=y+56;amp=22
            d.line((start,mid,start+w,mid),fill=(66,88,116))
            for j in range(L):
                a=start+w*j/L;b=start+w*(j+1)/L
                yv=mid-amp*(2*dd[j]-9)/9
                d.line((a,yv,b,yv),fill=VI if j<L//2 else CY,width=2)
                if j<L-1:
                    yn=mid-amp*(2*dd[j+1]-9)/9
                    d.line((b,yv,b,yn),fill=(96,125,157),width=1)
            ii=int(head*L)%L; jj=(ii+L//2)%L
            for k,color in [(ii,VI),(jj,CY)]:
                xx=start+w*(k+.5)/L; yv=mid-amp*(2*dd[k]-9)/9
                d.line((xx,mid,xx,yv),fill=color,width=1);dot(d,xx,yv,3,color)
        footer(d,t,'s(i) = (2d(i) − 9)/9     |     s(i + L/2) = −s(i)     |     20/20 cycles verified')
    else:
        header(d,'From arithmetic to a field hypothesis.','DIVERGENCE-FREE ANSATZ · NOT A PROPULSION MODEL')
        p=17;rr,dd=seq[p]; i=int((t-16)*2)%16; s=(2*dd[i]-9)/9
        center=(385,356); scale=131;rot=(t-16)*.16
        wire(d,center,scale,rot,True)
        # closed azimuthal loops, with direction reversals following the sign of s
        for v in [0,math.pi/3,2*math.pi/3,math.pi,4*math.pi/3,5*math.pi/3]:
            pts=[proj(xyz(2*math.pi*j/120,v),center,scale,rot) for j in range(121)]
            line(d,pts,CY if s>0 else VI,2)
            for j in range(3):
                u=(t*.22*(1 if s>0 else -1)+j*2*math.pi/3+v/8)%(2*math.pi)
                pos=proj(xyz(u,v),center,scale,rot)
                dot(d,*pos,4,INK)
                a=proj(xyz(u-.06*(1 if s>0 else -1),v),center,scale,rot)
                line(d,[a,pos],CY if s>0 else VI,3)
        box(d,748,143,498,464)
        text(d,773,165,'Candidate toroidal B field',26,INK,True)
        text(d,773,211,'B = B₀ s(t) f(ρ,z) eφ',29,CY)
        text(d,773,253,'Axisymmetric azimuthal field',17,MUT)
        text(d,773,284,'∇ · B = 0',32,GL,True)
        text(d,773,335,'Example control signal  /  p = 17',18,INK)
        d.rounded_rectangle((775,375,1217,391),radius=8,fill=(37,60,87))
        zero=996; side=zero+211*s
        d.rounded_rectangle((min(zero,side),375,max(zero,side),391),radius=7,fill=CY if s>0 else VI)
        d.line((zero,367,zero,399),fill=INK,width=2)
        text(d,773,410,f's = {s:+.3f}',23,CY if s>0 else VI,True)
        text(d,773,460,'Next: solve induced electric fields,',19,INK)
        text(d,773,488,'source currents, energy and stability.',19,INK)
        text(d,773,550,'No gravity control or thrust inferred.',18,GL)
        footer(d,t,'Illustrative field lines; time modulation requires a full Maxwell solution.')
    return im
out='Full-Reptend-Toroidal-Field-Study.mp4'
enc=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i in range(DURATION*FPS):enc.stdin.write(frame(i/FPS).tobytes())
enc.stdin.close();assert enc.wait()==0
print('20/20 exact arithmetic and toroidal antipode tests passed')
