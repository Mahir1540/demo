# KodUsta daily video helpers. A story file defines S=[(seconds,headline,draw(p,t,d))...] and calls ku.build(S,out,...)
import cairo,math,random,sys,os,subprocess,wave,numpy as np
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import film
from film import W,H,F,rgb,ez,pop
FONT='Montserrat'
class P(film.P):
    def font(s,z,b=True): s.c.select_font_face(FONT,0,1 if b else 0);s.c.set_font_size(z)
    def path(s,m,f,a=1):
        c=s.c;c.new_path();c.move_to(*m[0])
        for q in m[1:]: (c.curve_to if len(q)==6 else c.line_to)(*q)
        c.close_path();s.col(f,a);c.fill()
    def grp(s,x,y,k,fn,r=0):
        if k<=.01: return
        s.c.save();s.c.translate(x,y);s.c.rotate(r);s.c.scale(k,k);fn();s.c.restore()
k=lambda t,a,d=.45: pop((t-a)/d)
def person(p,x,y,s,mood,t,L,arms=(),look=0):
    """L: skin hair style(curly|cap|pony|bob|short) top apron beard glasses"""
    c=p.c;sk,hr,st=L['skin'],L['hair'],L['style'];c.save();c.translate(x,y+7*math.sin(t*2.3+x));c.scale(s,s)
    ph=x*.01
    if st=='curly':
        for i in range(13): a=math.pi*(.78+1.44*i/12);p.ci(math.cos(a)*205,math.sin(a)*195-10,72,hr)
        p.ci(-200,120,66,hr);p.ci(200,120,66,hr)
    if st=='bob': p.rr(-228,-190,456,400,150,hr)
    if st=='pony': p.ci(-235,-60,75,hr);p.ci(235,-60,75,hr);p.ci(-180,-90,22,L.get('band','#FFD60A'));p.ci(180,-90,22,L.get('band','#FFD60A'))
    p.path([(-250,900),(-250,420),(-250,270,-150,215,-60,205),(60,205),(150,215,250,270,250,420),(250,900)],L['top'])
    p.rr(-48,130,96,110,40,L.get('neck','#D99C76'));p.el(0,212,74,30,L.get('neck','#D99C76'))
    if L.get('apron'): p.rr(-130,330,260,600,34,L['apron']);p.ln([(-112,345),(-72,232)],L['apron'],20);p.ln([(112,345),(72,232)],L['apron'],20);p.rr(-70,470,140,90,18,L.get('pocket','#FFFFFF'),.55)
    if L.get('knit'):
        for i in range(-3,4): p.poly([(i*62-20,330),(i*62,300),(i*62+20,330),(i*62,360)],L['knit'])
    c.rotate(.035*math.sin(t*1.7+ph))
    p.ci(-190,18,36,sk);p.ci(190,18,36,sk);p.el(0,0,192,188,sk)
    if L.get('beard'):
        c.save();c.new_path();c.save();c.scale(193,190);c.arc(0,0,1,0,7);c.restore();c.clip();p.path([(-210,20),(-150,30,-150,70,-90,66),(-40,50,40,50,90,66),(150,70,150,30,210,20),(210,220),(-210,220)],hr);c.restore();p.el(0,104,64,34,sk)
    c.save();c.new_path();c.save();c.scale(195,191);c.arc(0,0,1,0,7);c.restore();c.clip()
    if st=='curly': [p.ci(-170+i*56,-150+abs(i-3)*10,62,hr) for i in range(7)]
    elif st in('bob','pony'): p.el(-70,-175,190,105,hr);p.el(110,-175,150,90,hr)
    elif st=='short': p.el(0,-190,230,115,hr);p.rr(-200,-120,40,110,10,hr);p.rr(160,-120,40,110,10,hr)
    elif st=='cap': p.rr(-200,-100,34,110,10,hr);p.rr(166,-100,34,110,10,hr)
    c.restore()
    if st=='cap':
        q=L['cap'];p.path([(-198,-62),(-205,-250,205,-250,198,-62)],q);p.path([(-120,-70),(-60,-120,240,-120,275,-52),(180,-78,20,-66,-120,-70)],L['brim']);p.ci(0,-205,16,L['brim'])
    if st=='short': p.path([(-150,-140),(-120,-240,60,-250,160,-150),(90,-120,-60,-130,-150,-140)],hr)
    for q in(-1,1): p.el(q*112,64,32,20,'#F2776B',.5)
    bl=(t+ph)%3.1<.12
    for q in(-1,1):
        ex=q*70
        if mood=='happy' or bl: p.arc(ex,14,29,math.pi*1.1,math.pi*1.9,'#2A1A22',10)
        else:
            R=48 if mood=='shock' else 42;o=look*12+5*math.sin(t*1.3)
            p.ci(ex,2,R,'#FFFFFF');p.ci(ex+o,6,R*.56,L.get('iris','#5A3418'));p.ci(ex+o,6,R*.3,'#1A0F12');p.ci(ex+o+8,-4,R*.17,'#FFFFFF')
        dd={'worry':-15,'shock':-6,'happy':-4,'calm':0,'angry':15}[mood];yy=-66 if mood!='shock' else -80
        p.ln([(ex-32*q,yy+dd),(ex+32*q,yy-dd)],L.get('brow',hr),12)
        if L.get('glasses'): p.arc(ex,4,58,0,7,L['glasses'],8)
    if L.get('glasses'): p.ln([(-13,0),(13,0)],L['glasses'],8)
    p.el(0,52,17,13,L.get('neck','#D99C76'))
    if mood=='shock': p.el(0,112,25,32,'#7A2230')
    elif mood=='worry': p.arc(0,136,34,math.pi*1.18,math.pi*1.82,'#7A2230',10)
    elif mood=='angry': p.ln([(-28,112),(0,104),(28,112)],'#7A2230',10)
    elif mood=='happy':
        c.new_path();c.arc(0,86,50,0,math.pi);c.close_path();p.col('#7A2230');c.fill();p.el(0,122,26,11,'#F27A7A');p.rr(-36,86,72,13,5,'#FFFFFF')
    else: p.arc(0,82,36,.3,math.pi-.3,'#7A2230',10)
    c.restore();c.save();c.translate(x,y+7*math.sin(t*2.3+x));c.scale(s,s)
    for a,b in arms:
        m=((a[0]+b[0])/2+(50 if a[0]>0 else -50),(a[1]+b[1])/2+40);c.new_path();c.move_to(*a);c.curve_to(*m,*m,*b);c.set_line_width(82);c.set_line_cap(1);p.col(L.get('sleeve',L['top']));c.stroke();p.ci(b[0],b[1],46,sk)
    c.restore()
def bubble(p,x,y,kk,title,sub=None,dot='#E54B73',f='#FFFFFF',w=720,tail=None,z=42,ink='#161A2C'):
    h=136 if sub else 112
    def d():
        p.rr(-w/2+4,-h/2+10,w,h,38,'#000000',.16)
        if tail: p.poly([(tail-34,h/2-12),(tail+34,h/2-12),(tail+(24 if tail>0 else -24),h/2+44)],f)
        p.rr(-w/2,-h/2,w,h,38,f);o=0
        if dot: p.ci(-w/2+64,0,33,dot);p.ci(-w/2+64,-7,11,'#FFFFFF');p.el(-w/2+64,16,18,10,'#FFFFFF');o=118
        if sub: p.tx(title,-w/2+o,-22,z,ink,al='l',mw=w-o-36);p.tx(sub,-w/2+o,32,29,'#667088',al='l',mw=w-o-36)
        elif dot: p.tx(title,-w/2+o,0,z,ink,al='l',mw=w-o-36)
        else: p.tx(title,0,0,z,ink,mw=w-56)
    p.at(x,y,kk,d)
def pill(p,x,y,kk,txt,f,ink='#FFFFFF',w=700,h=110,z=52): p.at(x,y,kk,lambda:(p.rr(-w/2+3,-h/2+9,w,h,h/2,'#000000',.18),p.rr(-w/2,-h/2,w,h,h/2,f),p.tx(txt,0,0,z,ink,mw=w-70)))
def phone(p,x,y,s,title,colr,items,t,url,btn='WhatsApp-da sifariş',t0=.4,tap=None):
    """items: 4 x (name,price,draw at 0,0 ~200 wide)"""
    c=p.c;c.save();c.translate(x,y);c.scale(s,s)
    p.rr(-330,-520,660,1060,80,'#000000',.2);p.rr(-330,-535,660,1060,80,'#0B0E1C');p.rr(-302,-507,604,1004,56,'#FFFFFF');p.rr(-80,-492,160,30,15,'#0B0E1C')
    p.rr(-270,-446,540,48,24,'#EEF1F6');p.tx(url,0,-422,25,'#667088',mw=460)
    p.rr(-280,-384,560,86,24,colr);p.tx(title,0,-341,42,'#FFFFFF',mw=500)
    for i,(n,pr,dr) in enumerate(items):
        cx=-142+284*(i%2);cy=-150+296*(i//2)
        def card():
            p.rr(-132,-138,264,280,26,'#F1F4F9');p.grp(0,-42,.82,dr);p.tx(n,0,66,29,'#161A2C',mw=240)
            if pr: p.tx(pr,0,108,33,colr)
        p.at(cx,cy,k(t,t0+i*.22),card)
    q=1+.05*math.sin(t*6) if tap is None or t<tap else 1-.1*math.exp(-(t-tap)*6)
    p.at(0,390,k(t,t0+1)*q,lambda:(p.rr(-250,-52,500,104,52,'#25C866'),p.tx(btn,0,0,37,'#FFFFFF',mw=440)))
    if tap and t>tap-.6:
        u=ez((t-tap+.6)/.6);a=max(0,1-(t-tap)*1.6) if t>tap else 0
        if a: p.arc(90,400,40+130*(t-tap),0,7,'#25C866',10)
        p.rr(90+160*(1-u)-26,410+160*(1-u),52,170,26,'#F2C49B');p.rr(90+160*(1-u)-17,416+160*(1-u),34,36,15,'#FFE3CB')
    c.restore()
def confetti(p,t,x=540,y=1000,seed=9,n=90):
    if t<=0: return
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(-math.pi*.95,-math.pi*.05);v=r.uniform(400,1250);X=x+math.cos(a)*v*t*.8;Y=y+math.sin(a)*v*t+620*t*t;co=r.choice(['#FF5C8A','#FFD60A','#2EDC7C','#4CC3FF','#B98CFF']);ro=r.random()*6+t*5
        if Y<H: p.grp(X,Y,1,lambda:p.rr(-12,-8,24,16,4,co),ro)
def headline(p,txt,t,y=320):
    ls=txt.split('\n');h=64+90*len(ls)
    p.at(W/2,y,pop(.55+t/.4),lambda:(p.rr(-480,-h/2,960,h,40,'#0B0F22',.9),[p.tx(x,0,(i-(len(ls)-1)/2)*88,66,'#FFD60A' if i==len(ls)-1 and i else '#FFFFFF',mw=880) for i,x in enumerate(ls)]))
def endcard(a,b,deco):
    def d(p,t,D):
        p.bg(a,b);r=random.Random(3)
        for i in range(30): p.ci(r.random()*W,(r.random()*H-t*40*(1+r.random()))%H,r.choice([4,6,9]),'#FFFFFF',.16)
        p.at(540,720,k(t,.15),lambda:p.tx('KodUsta',0,0,168,'#FFFFFF',mw=900))
        pill(p,540,930,k(t,.5),'150 AZN-dən','#FFD60A','#15172B',760,180,92)
        p.at(540,1085,k(t,.8),lambda:p.tx('1 il domen və hostinq daxil',0,0,48,'#FFFFFF',mw=880))
        q=k(t,1.1)*(1+.025*math.sin(t*6));pill(p,540,1235,q,'Mesaja «SAYT» yazın','#2EDC7C','#0B2A1A',800,140,58)
        deco(p,t)
    return d
def music(n,cuts,key=0,bpm=112,seed=1,hits=()):
    sr=48000;x=np.zeros(n+sr*3);rng=np.random.default_rng(seed);b=60/bpm;fr=lambda m:440*2**((m-69)/12)
    prog=[[0,4,7],[7,11,14],[9,12,16],[5,9,12]] if seed%2 else [[0,4,7],[5,9,12],[9,12,16],[7,11,14]]
    def add(at,sig,g):
        i=int(at*sr)
        if i<n: m=min(len(sig),len(x)-i);x[i:i+m]+=g*sig[:m]
    def pluck(f,d=.7): q=np.arange(int(d*sr))/sr;return np.exp(-q*7)*(np.sin(2*np.pi*f*q)+.45*np.sin(4*np.pi*f*q)*np.exp(-q*6)+.2*np.sin(6*np.pi*f*q)*np.exp(-q*12))*np.minimum(1,q/.003)
    def bell(f): q=np.arange(int(1.2*sr))/sr;return np.exp(-q*5)*(np.sin(2*np.pi*f*q)+.4*np.exp(-q*6)*np.sin(2*np.pi*f*2.76*q))
    def noise(d,dec): q=np.arange(int(d*sr))/sr;z=rng.standard_normal(len(q));return np.diff(z,prepend=0)*np.exp(-q*dec)
    q=np.arange(int(.25*sr))/sr;kick=np.exp(-q*16)*np.sin(2*np.pi*(50*q+5*(1-np.exp(-q*32))))
    scale=[0,2,4,7,9,12,14,16];bar=0;mel=[rng.choice(8,8) for _ in range(2)]
    while bar*4*b<n/sr:
        ch=prog[bar%4];t0=bar*4*b
        for j in range(8):
            add(t0+j*b/2,pluck(fr(60+key+ch[[0,1,2,1,0,2,1,2][j]])),.13)
            if j%2: [add(t0+j*b/2+o*.012,pluck(fr(60+key+z),.3),.06) for o,z in enumerate(ch)]
            add(t0+j*b/2,noise(.06,80),.02)
            if bar>0 and (j in(0,3,4,6)): add(t0+j*b/2,bell(fr(72+key+scale[mel[bar%2][j]])),.05)
        for j in(0,2): add(t0+j*b,kick,.34);add(t0+(j+1)*b,noise(.14,32),.06)
        for j in(0,1.5,2): add(t0+j*b,pluck(fr(36+key+ch[0]%12),.5),.2)
        bar+=1
    for c in hits: add(c,bell(1318),.07);add(c+.07,bell(1760),.07)
    for c in cuts: q=np.arange(int(.35*sr))/sr;add(c-.15,np.sin(np.pi*q/.35)*rng.standard_normal(len(q)),.025)
    return x[:n]
def build(S,out,label=None,hits=(),wipe='#FFD60A',shots=None,times=(.2,.55,.92),**mu):
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);p=P(c)
    def frame(i,t):
        d,h,fn=S[i];c.identity_matrix();c.save();fn(p,t,d);c.restore();headline(p,h,t if i else t+.4)
        if label: p.tx(label,540,1800,30,'#FFFFFF',a=.8)
        u=t/.28
        if i and u<1: x=W*ez(u);p.rr(x,-10,W*1.2,H+20,0,wipe)
    if shots:
        n=len(times);O=cairo.ImageSurface(cairo.FORMAT_RGB24,360*len(S),640*n);oc=cairo.Context(O)
        for i in range(len(S)):
            for r,q in enumerate(times): frame(i,S[i][0]*q);oc.save();oc.translate(i*360,r*640);oc.scale(1/3,1/3);oc.set_source_surface(sf);oc.paint();oc.restore()
        O.write_to_png(shots);return
    N=[round(s[0]*F) for s in S];tot=sum(N)/F;n=int(tot*48000);cuts=list(np.cumsum(N)/F)
    m=music(n,cuts[:-1],hits=hits,**mu);fo=np.ones(n);fo[-48000:]=np.linspace(1,0,48000);m*=fo;m*=.85/np.abs(m).max();wv=out+'.wav'
    w=wave.open(wv,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((m*32767).astype('<i2').tobytes());w.close()
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',wv,'-af','acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ac','2','-movflags','+faststart','-t',f'{tot:.3f}',out],stdin=subprocess.PIPE)
    for i in range(len(S)):
        for f in range(N[i]): frame(i,f/F);sf.flush();pr.stdin.write(sf.get_data())
    pr.stdin.close();print(out,tot,pr.wait());os.remove(wv)
# --- from 29 December: end card with the WhatsApp number. kind T|E|G|S sets the call
CALL=dict(T='Dostunuza göndərin',E='Yadda saxlayın',G='Nümunə istəyin',S='Mesaja «SAYT» yazın')
WA='WhatsApp: 055 850 75 55'
def endcard2(a,b,kind,deco,call=None):
    def d(p,t,D):
        p.bg(a,b);r=random.Random(3)
        for i in range(30): p.ci(r.random()*W,(r.random()*H-t*40*(1+r.random()))%H,r.choice([4,6,9]),'#FFFFFF',.16)
        p.at(540,690,k(t,.1),lambda:p.tx('KodUsta',0,0,168,'#FFFFFF',mw=900));y=880
        if kind=='S':
            pill(p,540,y,k(t,.35),'150 AZN-dən','#FFD60A','#15172B',700,150,84);p.at(540,y+125,k(t,.5),lambda:p.tx('1 il domen və hostinq daxil',0,0,48,'#FFFFFF',mw=880));y+=250
        q=k(t,.6)*(1+.02*math.sin(t*6));pill(p,540,y+20,q,WA,'#25C866','#06301A',940,160,62)
        pill(p,540,y+215,k(t,.9),call or CALL[kind],'#FFFFFF','#15172B',760,130,54)
        deco(p,t)
    return d
def tag(p,txt='Nümunə hekayə',y=486): p.rr(400,y-26,280,52,26,'#0B0F22',.55);p.tx(txt,540,y,28,'#FFFFFF')
