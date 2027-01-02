"""Cinematic helpers on top of film.py/kit.py: gradients, sea layers, camera, vignette, light, underwater, noise-based sound effects."""
import cairo,math,random,numpy as np
from film import W,H,rgb,ez,pop
def mix(a,b,q):
    q=max(0,min(1,q));A=rgb(a);B=rgb(b);return '#%02x%02x%02x'%tuple(int(255*(x+(y-x)*q)) for x,y in zip(A,B))
def ss(a,b,t): t=max(0,min(1,(t-a)/(b-a)));return t*t*(3-2*t)
def lin(p,x0,y0,x1,y1,st):
    g=cairo.LinearGradient(x0,y0,x1,y1)
    for o,h,a in st: g.add_color_stop_rgba(o,*rgb(h),a)
    p.c.set_source(g)
def glow(p,x,y,r,h,a=1,r0=0):
    g=cairo.RadialGradient(x,y,r0,x,y,r);c=rgb(h)
    for o in(0,.25,.5,.75,1): g.add_color_stop_rgba(o,*c,a*(1-o)**2)
    p.c.set_source(g);p.c.new_path();p.c.arc(x,y,r,0,7);p.c.fill()
def sky(p,stops):
    lin(p,0,-200,0,H,[(o,h,1) for o,h in stops]);p.c.paint()
def stars(p,t,n=90,y1=900,seed=4,a=1):
    r=random.Random(seed)
    for i in range(n): p.ci(r.uniform(-200,W+200),r.uniform(-200,y1),r.choice([1.5,2,2,3,4]),'#DCE9FF',a*(.35+.35*math.sin(t*(1+r.random()*2)+i)))
def moon(p,x,y,r=70,h='#FFF3CF'):
    glow(p,x,y,r*7,h,.28);glow(p,x,y,r*2.6,h,.35);p.ci(x,y,r,h);p.ci(x-r*.3,y-r*.2,r*.17,'#E3D3A4',.6);p.ci(x+r*.25,y+r*.3,r*.24,'#E3D3A4',.5);p.ci(x+r*.3,y-r*.35,r*.11,'#E3D3A4',.5)
def cloudband(p,y,t,h,a=.5,sp=12,seed=1,s=1):
    r=random.Random(seed)
    for i in range(7):
        x=(r.uniform(0,1700)+t*sp)%1700-300;w=r.uniform(180,420)*s;yy=y+r.uniform(-50,50);p.rr(x-w/2,yy,w,26*s,13*s,h,a);p.rr(x-w/3,yy-20*s,w*.55,28*s,14*s,h,a)
def wy(x,t,A,L,v,ph): return A*math.sin(x/L+t*v+ph)+.42*A*math.sin(x/(L*.43)-t*v*1.4+ph*2.1)
def wave(p,y,t,A,L,v,ph,top,bot,crest=None,ca=.5,x0=-260,x1=W+260,a=1,depth=420):
    c=p.c;c.new_path();c.move_to(x0,H+400);pts=[(x,y+wy(x,t,A,L,v,ph)) for x in range(x0,x1+20,20)]
    for q in pts: c.line_to(*q)
    c.line_to(x1,H+400);c.close_path();lin(p,0,y-A,0,y+depth,[(0,top,a),(1,bot,a)]);c.fill()
    if crest:
        n=len(pts)
        for j in range(int((x1-x0)/max(70,L*1.1))):
            k=int((j*max(70,L*1.1)+t*v*L*.5*(1 if ph%2<1 else -1)+ph*90)/20)%n;m=int(max(3,L/26)+(j*7)%5)
            if k+m<n: p.ln([(q[0],q[1]+6+A*.25) for q in pts[k:k+m]],crest,max(2,A*.16+1.5),ca)
def sea(p,y0,t,far,near,crest,n=7,between={},A=26,sp=1.0,ca=.35):
    """layers from horizon y0 to the camera; between={i:fn(ride)} draws fn after layer i, ride(x)=height of that wave at x"""
    for i in range(n):
        q=i/(n-1);y=y0+(H-y0-130)*q**1.55;a=3+A*q**1.1;L=46+190*q;v=(.7+.5*(1-q))*sp;ph=i*1.7
        wave(p,y,t,a,L,v,ph,mix(far,near,q),mix(far,near,min(1,q+.28)),mix(crest,near,.15*q),ca)
        if i in between: between[i](lambda x,y=y,a=a,L=L,v=v,ph=ph:y+wy(x,t,a,L,v,ph))
def glitter(p,x,y0,y1,t,h,a=.6,w0=16,w1=260,n=26,seed=3):
    r=random.Random(seed)
    for i in range(n):
        q=(i+.5)/n;y=y0+(y1-y0)*q**1.4;w=(w0+(w1-w0)*q)*(.35+.65*abs(math.sin(t*(1.3+r.random())+i*2.1)));xx=x+r.uniform(-.5,.5)*(w0+(w1-w0)*q)*.7
        p.ln([(xx-w/2,y),(xx+w/2,y)],h,2+6*q,a*(.4+.6*abs(math.sin(t*2.1+i*1.3)))*(1-.5*q))
def vignette(p,a=.62,x=W/2,y=940,r0=420,r1=1250,h='#01040E'):
    g=cairo.RadialGradient(x,y,r0,x,y,r1);g.add_color_stop_rgba(0,*rgb(h),0);g.add_color_stop_rgba(1,*rgb(h),a);p.c.set_source(g);p.c.paint()
def cam(c,q,a=(1.06,0,0),b=(1.14,0,0),t=0,roll=.010,x=W/2,y=940):
    """move from (scale,dx,dy) a to b; gentle boat-like roll"""
    e=q*q*(3-2*q)*.5+q*.5;s=a[0]+(b[0]-a[0])*e;dx=a[1]+(b[1]-a[1])*e;dy=a[2]+(b[2]-a[2])*e
    c.translate(x,y);c.rotate(roll*math.sin(t*1.15));c.scale(s,s);c.translate(-x+dx,-y+dy+5*math.sin(t*1.7))
def splash(p,x,y,u,s=1,h='#DDF3FF',n=16,seed=1):
    if u<0 or u>1.1: return
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(-2.7,-.45);v=r.uniform(260,620)*s;xx=x+math.cos(a)*v*u;yy=y+math.sin(a)*v*u+760*s*u*u
        p.ci(xx,yy,r.uniform(5,14)*s*(1-.6*u),h,max(0,.9-u*.8))
    p.c.save();p.c.translate(x,y);p.c.scale(1,.25);p.arc(0,0,60*s+260*s*u,0,7,h,10*s*(1.1-u)+1);p.c.restore()
def under(p,t,top='#1B6C93',mid='#0B3358',bot='#020A1C',surf=520,light='#BFEFFF',rays=.22):
    """underwater background with the surface seen from below at y=surf"""
    lin(p,0,surf-60,0,H,[(0,top,1),(.45,mid,1),(1,bot,1)]);p.c.paint()
    for i in range(7):
        x=40+i*170+50*math.sin(t*.5+i);w=40+28*math.sin(i*2.2+t*.7);c=p.c;c.new_path();c.move_to(x,surf);c.line_to(x+w,surf);c.line_to(x+w*2.4-240,H);c.line_to(x-w*1.4-240,H);c.close_path();lin(p,0,surf,0,1650,[(0,light,rays),(1,light,0)]);c.fill()
    r=random.Random(8)
    for i in range(34): y=(r.uniform(surf,H)-t*r.uniform(8,26)-surf)%(H-surf)+surf;p.ci(r.uniform(-100,W+100)+14*math.sin(t+i),y,r.uniform(1.5,4),light,.25)
def surface(p,t,surf=520,h='#BFEFFF',sky0='#0B1E46',sky1='#3E7FAE'):
    c=p.c;c.new_path();c.move_to(-260,-400);xs=list(range(-260,W+280,20));pts=[(x,surf+wy(x,t,16,110,1.3,0)) for x in xs]
    for q in reversed(pts): c.line_to(*q) if q is not pts[-1] else c.line_to(W+260,-400) or c.line_to(*q)
    c.close_path();lin(p,0,-100,0,surf,[(0,sky0,1),(1,sky1,1)]);c.fill();p.ln(pts,h,12,.85);p.ln([(x,y+20) for x,y in pts],h,5,.35)
def bubbles(p,x,y,t,n=14,w=90,hh=520,seed=2,h='#D8F6FF',s=1):
    r=random.Random(seed)
    for i in range(n):
        q=(t*r.uniform(.35,.8)+r.random())%1;xx=x+r.uniform(-w,w)+16*math.sin(t*4+i);yy=y-q*hh;R=r.uniform(6,20)*s*(.5+.6*q)
        p.arc(xx,yy,R,0,7,h,3);p.ci(xx-R*.35,yy-R*.35,R*.2,h,.9)
# ---- sound
SR=48000
def T(d): return np.arange(int(d*SR))/SR
def N(m): return 440*2**((m-69)/12)
class Mix:
    def __init__(s,n,seed=7): s.n=n;s.x=np.zeros(n);s.r=np.random.default_rng(seed)
    def add(s,at,y,a=1):
        i=int(at*SR)
        if i<0: y=y[-i:];i=0
        if i<s.n: m=min(s.n,i+len(y));s.x[i:m]+=a*y[:m-i]
    def band(s,d,lo,hi,order=2):
        from scipy.signal import butter,sosfilt
        y=sosfilt(butter(order,[lo,hi],'band',fs=SR,output='sos'),s.r.standard_normal(len(T(d))+2000))[2000:];return y/(np.abs(y).std()*3+1e-9)*.5
    def env(s,y,a=.3,b=.5):
        d=len(y)/SR;q=np.arange(len(y))/SR;return y*np.minimum(1,q/a)*np.minimum(1,(d-q)/b)
    def swell(s,at,d,g=.1,lo=120,hi=1100,per=3.3):
        y=s.band(d,lo,hi);q=np.arange(len(y))/SR;z=s.band(d,1500,6000)[:len(y)]
        m=.45+.55*np.sin(2*np.pi*q/per-1.2)**2;s.add(at,s.env(y*m+.35*z*m**3,.25,.35),g)
    def wind(s,at,d,g=.06):
        y=s.band(d,280,720);q=np.arange(len(y))/SR;s.add(at,s.env(y*(.6+.4*np.sin(q*1.9)*np.sin(q*.7+1)),.3,.4),g)
    def splash(s,at,g=.2,d=.7): y=s.band(d,500,7000);q=np.arange(len(y))/SR;z=s.band(d,90,500);s.add(at,(y*np.exp(-q*7)+z*np.exp(-q*9)*1.2)*np.minimum(1,q/.008),g)
    def under(s,at,d,g=.12):
        y=s.band(d,40,240);s.add(at,s.env(y,.05,.15),g);q0=.1
        while q0<d-.2:
            q=T(.09);f=s.r.uniform(260,620);s.add(at+q0,np.sin(np.pi*q/.09)*np.sin(2*np.pi*(f*q+f*3.2*q*q)),g*.55);q0+=s.r.uniform(.07,.3)
    def heart(s,at,d,g=.4,per=.8):
        k=0;q=T(.3)
        while k<d-.3: s.add(at+k,np.exp(-q*17)*np.sin(2*np.pi*(50*q+3*(1-np.exp(-q*30)))),g);s.add(at+k+.22,np.exp(-q*19)*np.sin(2*np.pi*46*q),g*.7);k+=per
    def breath(s,at,d,g=.08,per=1.1,shiver=False):
        k=0;i=0
        while k<d-.4:
            L=per*.42;y=s.band(L,500 if i%2 else 900,2200 if i%2 else 3800);q=np.arange(len(y))/SR;e=np.sin(np.pi*q/L)**1.5
            if shiver: e=e*(.5+.5*np.sin(2*np.pi*13*q))
            s.add(at+k,y*e,g*(1 if i%2 else .75));k+=per/2;i+=1
    def heli(s,at,d,g=.2,a=.4,b=.4):
        q=T(d);y=s.band(d,60,900)[:len(q)];bl=np.maximum(0,np.sin(2*np.pi*11.5*q))**5;th=np.sin(2*np.pi*46*q);w=.12*np.sin(2*np.pi*410*q+2*np.sin(2*np.pi*5*q))*.3
        s.add(at,s.env(y*(.25+1.2*bl)+.7*th*bl+w,a,b),g)
    def horn(s,at,d=1.6,g=.12):
        q=T(d);y=sum(np.sin(2*np.pi*f*q)/k for f in(98,98.6,123.5) for k in(1,2));s.add(at,s.env(y,.12,.5),g/3)
    def boom(s,at,g=.5,d=1.6): q=T(d);s.add(at,np.exp(-q*3)*np.sin(2*np.pi*(38*q+9*(1-np.exp(-q*12)))),g)
    def riser(s,at,d,g=.1):
        y=s.band(d,400,5000);q=np.arange(len(y))/SR;s.add(at,y*(q/d)**2.5,g)
    def pad(s,at,d,ms,g=.04,a=.6,b=.8,trem=0):
        q=T(d);y=sum(np.sin(2*np.pi*N(m)*q+.3*np.sin(2*np.pi*.17*q+m))+.35*np.sin(2*np.pi*N(m)*1.004*q)+.18*np.sin(4*np.pi*N(m)*q) for m in ms)
        if trem: y=y*(.65+.35*np.sin(2*np.pi*trem*q))
        s.add(at,s.env(y,min(a,d/2),min(b,d/2)),g)
    def pluck(s,at,m,g=.06,dec=6,d=1.1): q=T(d);f=N(m);s.add(at,np.exp(-q*dec)*(np.sin(2*np.pi*f*q)+.3*np.sin(4*np.pi*f*q)*np.exp(-q*5))*np.minimum(1,q/.004),g)
