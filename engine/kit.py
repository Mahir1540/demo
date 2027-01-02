"""Fast-cut Shorts kit on top of film.py: several shots per scene, big 2-4 word captions, optional sound cues.
A story folder has story.py (S, SAY), v.pkl (from tts.py) and scenes.py which calls kit.main(scene, SRC, music, cues).
scene(p,id,t,d,l) draws one frame; use cut() inside it to change picture every 2-3 s."""
import film,cairo,math,re,sys,os,pickle,subprocess,wave,numpy as np
from film import P,W,H,F,ez,pop
def cut(t,d,fr):
    """fr = shot start fractions after the first, e.g. (.35,.7) -> (shot index, time in shot, shot length)"""
    e=[0]+[f*d for f in fr]+[d]
    for i in range(len(e)-1):
        if t<e[i+1] or i==len(e)-2: return i,t-e[i],e[i+1]-e[i]
def zoom(c,q,a=1.0,b=1.06,x=W/2,y=1000):
    s=a+(b-a)*q;c.translate(x,y);c.scale(s,s);c.translate(-x,-y)
def chunks(s):  # "~" in a caption = space that must not be split (10~min)
    o=[]
    for part in re.findall(r'(?:[^.,?!:]|[.,:](?=\d))+[.,?!:]*',s):
        ws=part.split();n=len(ws);cur=[]
        k=max(1,math.ceil(n/4))
        while ws:
            m=math.ceil(len(ws)/k) if k else len(ws);m=max(1,m)
            while m>1 and len(' '.join(ws[:m]))>25: m-=1
            o.append(' '.join(ws[:m]));ws=ws[m:];k=max(1,k-1)
    # a lone short word joins its neighbour when it fits
    r=[]
    for x in o:
        if r and len(x.split())==1 and len(r[-1]+x)<24 and r[-1][-1] not in '.?!': r[-1]+=' '+x
        else: r.append(x)
    return r
def caption(p,s,t,d,y=1490):
    cs=chunks(s);w=[len(x)+(5 if x[-1] in '.?!' else 2 if x[-1]==',' else 0) for x in cs];tot=sum(w);a=0
    for i,x in enumerate(cs):
        b=a+w[i]/tot*d
        if t<b or i==len(cs)-1:
            x=x.rstrip('.,:').replace('~',' ');z=76;p.font(z);ww=p.c.text_extents(x).x_advance
            if ww>880: z*=880/ww;ww=880
            k=.9+.1*pop((t-a)/.18)
            p.at(W/2,y,k,lambda:(p.rr(-ww/2-38,-66,ww+76,132,34,'#05070F',.82),p.tx(x,0,0,z,'#FFFFFF')));return
        a=b
def headline(p,txt,t,big):
    ls=txt.split('\n');zs=[150,72] if big else [70]*len(ls);hs=[z*1.28 for z in zs];h=sum(hs)+44
    def d():
        p.rr(-490,-h/2,980,h,40,'#070B1A',.88);y=-h/2+22
        for i,x in enumerate(ls): p.tx(x,0,y+hs[i]/2,zs[i],'#FFD60A' if (i==0 if big else i==len(ls)-1) else '#FFFFFF',mw=900);y+=hs[i]
    p.at(W/2,300 if not big else 320,1 if big else pop(t/.35),d)
def head_at(h,t,d):
    """'first|.43:second|.7:third' -> headline shown now and its own time"""
    r,t0=None,0
    for x in h.split('|'):
        f,s=(float(x.split(':',1)[0]),x.split(':',1)[1]) if r is not None else (0,x)
        if r is None or t>=f*d: r,t0=s,f*d
    return r,t-t0
def plan(l,cps=17):
    import story
    v=pickle.load(open('v.pkl','rb'));sc=[]
    for id,h,n in story.S:
        a=v.get((l,id));d=len(a)/48000+.4 if a is not None else max(3.4,len(n[l])/cps+.5)
        d+=getattr(story,'EXTRA',{}).get(id,0)
        if id==story.S[-1][0]: d+=.6
        sc.append((id,h[l],n[l],round(d*F)/F,a))
    return sc
def build(l,out,scene,src,music,sheet=None):
    import story;EX=getattr(story,'EXTRA',{});sc=plan(l);tot=sum(s[3] for s in sc);sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);p=P(c)
    def frame(i,t):
        id,h,n,d,a=sc[i];h,ht=head_at(h,t,d);c.identity_matrix();c.save();scene(p,id,t,d,l);c.restore();c.identity_matrix()
        headline(p,h,ht,i==0);vd=len(a)/48000 if a is not None else d-.3-EX.get(id,0)
        caption(p,n,t-.12,vd);p.rr(150,1590,780,44,20,'#05070F',.35);p.tx(src[l],540,1612,24,'#FFFFFF',False,a=.85,mw=750)
    if sheet:
        qs=(.04,.22,.42,.6,.78,.96);k=.22;w,h=int(W*k),int(H*k)
        O=cairo.ImageSurface(cairo.FORMAT_RGB24,w*len(sc),h*len(qs));oc=cairo.Context(O)
        for i in range(len(sc)):
            for r,q in enumerate(qs): frame(i,sc[i][3]*q);oc.save();oc.translate(i*w,r*h);oc.scale(k,k);oc.set_source_surface(sf);oc.paint();oc.restore()
        O.write_to_png(sheet);print(l,round(tot,1));return
    n=int(tot*48000);vo=np.zeros(n);x=0;st={}
    for s in sc:
        st[s[0]]=(x,s[3])
        if s[4] is not None: i=int((x+.12)*48000);m=min(n,i+len(s[4]));vo[i:m]+=s[4][:m-i]
        x+=s[3]
    mu=music(n,st)
    if np.any(vo):
        vo*=.6/np.abs(vo).max();e=np.convolve(np.abs(vo)[::480],np.ones(30)/30,'same');e=np.interp(np.arange(n)/480,np.arange(len(e)),e);mu=mu*(1-.55*np.minimum(1,e/.03))
    mix=vo+mu*.8;fo=np.ones(n);fo[-14400:]=np.linspace(1,0,14400);mix*=fo;mix*=.9/np.abs(mix).max()
    w=wave.open(out+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((mix*32767).astype('<i2').tobytes());w.close()
    tmp=out.replace('.mp4','.part.mp4')
    pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -i {out}.wav -af acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-13.7:TP=-1.5:LRA=7,aresample=48000 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 -movflags +faststart -shortest {tmp}'.split(),stdin=subprocess.PIPE)
    for i,s in enumerate(sc):
        for f in range(round(s[3]*F)): frame(i,f/F);sf.flush();pr.stdin.write(sf.get_data())
    pr.stdin.close();r=pr.wait()
    if r==0: os.replace(tmp,out)
    print(l,round(tot,1),r)
def main(scene,src,music):
    """python3 scenes.py en out.mp4   |   python3 scenes.py en - sheet.png"""
    build(sys.argv[1],sys.argv[2],scene,src,music,sys.argv[3] if len(sys.argv)>3 else None)
