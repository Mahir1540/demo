import cairo,math,random,sys,subprocess,pickle,numpy as np,story,wave
W,H,F=1080,1920,30
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def ez(t): t=max(0,min(1,t)); return 1-(1-t)**3
def pop(t):
    t=max(0,min(1,t)); return 1+2.4*(t-1)**3+1.4*(t-1)**2 if t<1 else 1
class P:
    def __init__(s,c): s.c=c
    def col(s,h,a=1): s.c.set_source_rgba(*rgb(h),a)
    def rr(s,x,y,w,h,r,f,a=1):
        c=s.c;c.new_path();r=min(r,w/2,h/2)
        c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path();s.col(f,a);c.fill()
    def ci(s,x,y,r,f,a=1): s.c.new_path();s.c.arc(x,y,r,0,7);s.col(f,a);s.c.fill()
    def el(s,x,y,a,b,f,al=1):
        c=s.c;c.save();c.translate(x,y);c.scale(a,b);c.new_path();c.arc(0,0,1,0,7);c.restore();s.col(f,al);c.fill()
    def poly(s,pts,f,a=1):
        s.c.new_path();[s.c.line_to(*p) for p in pts];s.c.close_path();s.col(f,a);s.c.fill()
    def ln(s,pts,f,w=8,a=1):
        c=s.c;c.new_path();[c.line_to(*p) for p in pts];c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);s.col(f,a);c.stroke()
    def arc(s,x,y,r,a,b,f,w=8): s.c.new_path();s.c.arc(x,y,r,a,b);s.c.set_line_width(w);s.c.set_line_cap(1);s.col(f);s.c.stroke()
    def font(s,z,b=True): s.c.select_font_face('DejaVu Sans',0,1 if b else 0);s.c.set_font_size(z)
    def tx(s,t,x,y,z,f,b=True,al='c',mw=None,a=1):
        s.font(z,b);w=s.c.text_extents(t).x_advance
        if mw and w>mw: z*=mw/w;s.font(z,b);w=mw
        s.c.move_to(x-(w/2 if al=='c' else 0),y+z*.36);s.col(f,a);s.c.show_text(t)
    def bg(s,a,b):
        g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*rgb(a));g.add_color_stop_rgb(1,*rgb(b));s.c.set_source(g);s.c.paint()
    def at(s,x,y,k,fn):
        if k<=0.01:return
        s.c.save();s.c.translate(x,y);s.c.scale(k,k);fn();s.c.restore()
SK='#E8B08A'
def stars(p,t,col='#FFFFFF'):
    r=random.Random(4)
    for i in range(45): p.ci(r.random()*W,r.random()*1300,r.choice([2,3,4]),col,.35+.35*math.sin(t*2+i))
def head(p,x,y,s,mood,t,hood=False):
    c=p.c;c.save();c.translate(x,y+8*math.sin(t*2.2));c.scale(s,s);c.rotate(.03*math.sin(t*1.7))
    if hood:
        p.el(0,330,250,230,'#4B3B8F');p.ci(0,0,225,'#4B3B8F');p.poly([(-90,-190),(0,-290),(90,-190)],'#4B3B8F');p.el(0,25,165,170,'#1B1535');p.el(0,35,140,140,SK)
    else:
        p.el(0,350,235,230,'#3B6FD4');p.poly([(-70,150),(70,150),(0,290)],'#FFFFFF');p.poly([(-20,190),(20,190),(32,320),(0,360),(-32,320)],'#F2B632')
        p.rr(-45,120,90,90,30,'#D99C76');p.ci(-190,15,38,SK);p.ci(190,15,38,SK);p.el(0,0,190,190,SK)
        c.save();c.new_path();c.arc(0,0,194,0,7);c.clip();p.el(0,-190,230,118,'#2E2430');c.restore();p.ci(-60,-175,50,'#2E2430');p.ci(20,-190,58,'#2E2430');p.ci(95,-165,45,'#2E2430')
    p.el(-105,60,30,18,'#F08A7A',.6);p.el(105,60,30,18,'#F08A7A',.6)
    blink=(t%3.1)<.12
    for q in(-1,1):
        ex=q*68
        if mood=='happy' or blink: p.arc(ex,12,28,math.pi*1.1,math.pi*1.9,'#2A1A22',9)
        else:
            R=44 if mood in('shock','worry') else 38
            p.ci(ex,0,R,'#FFFFFF');p.ci(ex+7*math.sin(t*1.3),5,R*.5,'#3A2418');p.ci(ex+7+7*math.sin(t*1.3),-3,R*.16,'#FFFFFF')
        d={'sly':14,'angry':16,'worry':-14,'shock':-6,'happy':-4,'calm':0}[mood]
        p.ln([(ex-34*q,-62+d),(ex+34*q,-62-d)],'#2E2430',11)
    if not hood:
        for q in(-1,1): p.arc(q*68,2,56,0,7,'#20304F',7)
        p.ln([(-12,0),(12,0)],'#20304F',7)
    if mood=='shock': p.el(0,105,26,34,'#7A2230')
    elif mood=='worry': p.arc(0,128,34,math.pi*1.15,math.pi*1.85,'#7A2230',9)
    elif mood in('happy',): c.new_path();c.arc(0,80,52,0,math.pi);c.close_path();p.col('#7A2230');c.fill()
    elif mood=='sly': p.arc(14,70,44,.25,math.pi*.75,'#7A2230',9)
    else: p.ln([(-28,100),(28,100)],'#7A2230',9)
    c.restore()
def bubble(p,y,k,title,sub,dot,f='#FFFFFF'):
    def d():
        p.rr(-400,-68,800,136,34,f);p.ci(-335,0,36,dot);p.tx(title,-275,-20,40,'#161A2C',al='l',mw=650);p.tx(sub,-275,34,27,'#667088',False,al='l',mw=650)
    p.at(W/2,y,k,d)
def printer(p,x,y,t,on,paper):
    p.rr(x-200,y-60,400,190,30,'#D9DEEA');p.rr(x-200,y+50,400,80,30,'#AEB6CA');p.rr(x-140,y-20,280,26,12,'#39415C')
    if paper: p.rr(x-110,y-190,220,150,8,'#FFFFFF');[p.ln([(x-80,y-160+i*32),(x+70,y-160+i*32)],'#C6CCDA',8) for i in range(3)]
    p.ci(x+150,y+88,14,'#2EDC7C' if on else ('#FF3B4A' if int(t*3)%2 else '#7A1E28'))
def desk(p,f,g='#00000022'): p.rr(-20,1500,W+40,460,0,f)
def bank(p,x,y,s,f,win):
    c=p.c;c.save();c.translate(x,y);c.scale(s,s)
    p.poly([(-330,-150),(0,-310),(330,-150)],f);p.rr(-310,-150,620,40,6,win)
    for i in range(5): p.rr(-270+i*122,-110,52,250,10,f)
    p.rr(-340,140,680,50,10,f);p.ci(0,-205,34,win);c.restore()
T={'usd':{'en':'million','tr':'milyon','az':'milyon'}}
L={ 'log':{'en':'Transfer record','tr':'Transfer kaydı','az':'Köçürmə qeydi'},'none':{'en':'No data','tr':'Veri yok','az':'Məlumat yoxdur'},
 'inside':{'en':'Access: open','tr':'Erişim: açık','az':'Giriş: açıqdır'},'net':{'en':'Bank network','tr':'Banka ağı','az':'Bank şəbəkəsi'},
 'off':{'en':'Records: off','tr':'Kayıtlar: kapalı','az':'Qeydlər: sönülü'},'pr':{'en':'Printer','tr':'Yazıcı','az':'Printer'},
 'ord':{'en':'Payment order','tr':'Ödeme talimatı','az':'Ödəniş sifarişi'},'tot':{'en':'Total: $951 million','tr':'Toplam: 951 milyon $','az':'Cəmi: 951 milyon $'},
 'q':{'en':'Bank asks: is this right?','tr':'Banka soruyor: doğru mu?','az':'Bank soruşur: düzdür?'},'sav':{'en':'$20 million saved','tr':'20 milyon $ kurtuldu','az':'20 milyon $ xilas oldu'},
 'st':{'en':'STOPPED','tr':'DURDURULDU','az':'DAYANDIRILDI'},'gone':{'en':'$81 million gone','tr':'81 milyon $ gitti','az':'81 milyon $ getdi'},
 'src':{'en':'True story · Sources: Reuters, The Daily Star','tr':'Gerçek hikâye · Kaynak: Reuters, The Daily Star','az':'Real hadisə · Mənbə: Reuters, The Daily Star'}}
def scene(p,id,t,d,l):
    g=lambda k:L[k][l]; k=lambda a:pop((t-a)/.45)
    if id=='hook':
        p.bg('#0E1238','#2B1B4D');stars(p,t);bank(p,540,1420,1.25,'#5B63A8','#F7D046');desk(p,'#1C1838')
        head(p,540,900,1.15,'sly',t,True)
        for i in range(7):
            q=(t*.35+i/7)%1;x=540+(i-3)*140+30*math.sin(t+i);p.at(x,1420-q*820,.9,lambda:(p.rr(-60,-32,120,64,10,'#37C871'),p.ci(0,0,20,'#D8FFE6'),p.tx('$',0,0,26,'#1C7A43')))
    elif id=='printer':
        p.bg('#FFE3C2','#F7B6A8');p.rr(90,620,900,640,40,'#FFF6E6');p.rr(150,680,240,300,16,'#8CC9EE');p.rr(690,680,240,300,16,'#8CC9EE');p.ln([(270,680),(270,980)],'#FFF6E6',12);p.ln([(810,680),(810,980)],'#FFF6E6',12)
        desk(p,'#B27A4B');head(p,330,1130,1,'calm' if t<d*.45 else 'worry',t);printer(p,765,1390,t,t<d*.4,t<d*.4)
        bubble(p,560,k(d*.45),g('pr')+': ✕',g('log')+': '+g('none'),'#FF4757')
    elif id=='hack':
        p.bg('#1A0F3C','#3A1D63');stars(p,t,'#B18CFF');desk(p,'#22143F');head(p,540,1130,1.05,'sly',t,True)
        p.rr(300,1390,480,300,26,'#0D1024');p.rr(320,1410,440,250,16,'#142B4A');[p.ln([(350,1450+i*42),(350+(130+90*((i*7)%4))*min(1,ez(t-.3*i)),1450+i*42)],'#38E1A0',12) for i in range(5)]
        bubble(p,560,k(.4),g('inside'),g('net'),'#2EDC7C');bubble(p,725,k(1.6),g('off'),g('net'),'#FF4757','#FFE1E4')
    elif id=='orders':
        p.bg('#0A3A78','#06183C');stars(p,t,'#8FD0FF')
        n=min(35,int(35*ez(t/(d*.75))))
        for i in range(n): x=190+(i%7)*117;y=600+(i//7)*150;p.rr(x-48,y-58,96,116,12,'#FFFFFF');p.ln([(x-28,y-28),(x+28,y-28)],'#B9C5DC',7);p.ln([(x-28,y-8),(x+12,y-8)],'#B9C5DC',7);p.tx('$',x,y+30,38,'#24A65B')
        p.at(540,1390,k(d*.55),lambda:(p.rr(-430,-65,860,130,40,'#FFD60A'),p.tx(g('tot'),0,0,54,'#15172B',mw=800)))
    elif id=='typo':
        p.bg('#0C6B62','#063A3F');desk(p,'#0A2F33')
        def pap(): 
            p.rr(-420,-150,840,300,30,'#FFFFFF');p.tx(g('ord'),0,-95,32,'#7A8499',False);p.tx('F',-303,20,96,'#161A2C');p.rr(-268,-42,186,122,18,'#FFD0D4');p.tx('an',-175,20,96,'#E5283C');p.tx('dation',103,20,96,'#161A2C')
            if t>d*.35: q=ez((t-d*.35)/.5);p.ln([(-262,98),(-262+176*q,98)],'#E5283C',12)
        p.at(540,690,k(.15),pap)
        head(p,540,1190,.95,'shock' if t<d*.62 else 'happy',t)
        if t>d*.42: bubble(p,1450 if False else 910,k(d*.42) if t<d*.68 else 1,g('q') if t<d*.68 else g('sav'),g('ord'),'#FFB020' if t<d*.68 else '#2EDC7C','#FFFFFF' if t<d*.68 else '#DDFBE8')
    elif id=='jupiter':
        al=t>d*.5;p.bg('#5A1836' if al and int(t*4)%2 else '#3B1A5E','#14102E');stars(p,t)
        p.ci(540,800,215,'#E8A765');p.c.save();p.c.new_path();p.c.arc(540,800,215,0,7);p.c.clip()
        for y,h,f in((640,34,'#C97F48'),(730,50,'#F6CF9B'),(820,42,'#C97F48'),(910,36,'#F6CF9B')):p.rr(300,y,480,h,0,f)
        p.el(620,850,48,28,'#C8503C');p.c.restore()
        p.rr(526,1080,28,520,8,'#8A93AD');desk(p,'#1E1636')
        p.at(540,1180,k(.3),lambda:(p.rr(-330,-75,660,150,24,'#1F9D61'),p.tx('JUPITER ST',0,0,76,'#FFFFFF',mw=600)))
        if al: p.at(540,1395,k(d*.55),lambda:(p.rr(-400,-70,800,140,40,'#FF3B4A'),p.tx(g('st'),0,0,66,'#FFFFFF',mw=720)))
    elif id=='casino':
        p.bg('#4A0D2B','#16061A');[p.ci(60+i*96,560+(10*math.sin(i)),13,'#FFD60A' if (i+int(t*5))%2 else '#7A5A10') for i in range(11)]
        p.rr(190,650,700,560,50,'#C6274B');p.rr(240,710,600,330,30,'#FFF4DC')
        for i in range(3):
            x=340+i*200;p.rr(x-85,740,170,270,18,'#FFFFFF');o=['7','$','★'];s=o[int(t*9+i)%3] if t<d*(.3+.12*i) else '$';p.tx(s,x,875,130,'#D8203F' if s!='$' else '#24A65B')
        p.rr(330,1090,420,60,20,'#7E1430');p.rr(890,820,34,230,14,'#D9DEEA');p.ci(907,810,38,'#FFD60A')
        desk(p,'#2A0B22')
        r=random.Random(2)
        for i in range(26): x=r.uniform(230,850);q=ez((t-.5-i*.08)/.6);p.at(x,1250+(1470-r.random()*110-1250)*q,1 if q>0 else 0,lambda:(p.ci(0,0,34,'#E0A400'),p.ci(0,0,25,'#FFD60A')))
        p.at(540,1285,k(d*.4),lambda:(p.rr(-380,-62,760,124,40,'#15172B'),p.tx(g('gone'),0,0,54,'#FF6B78',mw=700)))
    else:
        p.bg('#3A1470','#0C0820');stars(p,t,'#FFE27A');head(p,540,1000,1.1,'happy',t);desk(p,'#1A0E38')
        p.at(540,640,k(.3),lambda:(p.rr(-430,-90,860,180,44,'#FFD60A'),p.tx('F O U N D A T I O N',0,0,60,'#15172B',mw=800)))
        r=random.Random(9)
        for i in range(70):
            a=r.uniform(-math.pi,0);v=r.uniform(300,1100);u=max(0,t-.4);x=540+math.cos(a)*v*u;y=900+math.sin(a)*v*u+520*u*u
            if t>.4 and y<H: p.rr(x,y,20,13,4,r.choice(['#FF5C8A','#FFD60A','#2EDC7C','#4CC3FF','#B98CFF']))
def headline(p,txt,t,last):
    ls=txt.split('\n');h=60+88*len(ls)
    def d():
        p.rr(-490,-h/2,980,h,36,'#090D20',.86);[p.tx(x,0,(i-(len(ls)-1)/2)*84,66,'#FFD60A' if last or i else '#FFFFFF',mw=900) for i,x in enumerate(ls)]
    p.at(W/2,330,pop(t/.4),d)
def chunks(p,s):
    p.font(46);o=[];cur=''
    for w in s.split():
        n=(cur+' '+w).strip()
        if p.c.text_extents(n).x_advance>820 and cur: o.append(cur);cur=w
        else: cur=n
        if w[-1] in'.?!' : o.append(cur);cur=''
    if cur:o.append(cur)
    return o
def caption(p,s,t,d):
    import re
    pg=[]
    for q in re.findall(r'[^.?!]+[.?!]+',s): ls=chunks(p,q.strip());pg+=[ls[i:i+2] for i in range(0,len(ls),2)]
    pg=[[x.replace('efbiay','FBI').replace('fbi','FBI') for x in g] for g in pg];tot=sum(len(x) for g in pg for x in g);a=0
    for g in pg:
        b=a+sum(map(len,g))/tot*d
        if t<b or g is pg[-1]:
            h=34+64*len(g);p.rr(70,1585,940,h,28,'#05070F',.8);[p.tx(x,540,1585+17+32+i*64,46,'#FFFFFF',mw=890) for i,x in enumerate(g)];return
        a=b
def music(n,cuts):
    sr=48000;t=np.arange(n)/sr;x=np.zeros(n);rng=np.random.default_rng(1)
    ch=[(55,82.4,110,130.8),(43.65,65.4,87.3,110),(49,73.4,98,123.5),(41.2,61.7,82.4,103.8)]
    for b in range(0,int(n/sr/4)+1):
        i0=int(b*4*sr);i1=min(n,i0+4*sr)
        if i0>=n:break
        tt=np.arange(i1-i0)/sr;e=np.minimum(1,tt/.4)*np.minimum(1,(4-tt)/.4)
        for f in ch[b%4]: x[i0:i1]+=.055*e*(np.sin(2*np.pi*f*2*tt)+.4*np.sin(2*np.pi*f*2.006*tt))
        for j in range(16):
            s=i0+int(j*.25*sr);m=min(n,s+int(.22*sr))
            if s<n: q=np.arange(m-s)/sr;f=ch[b%4][[0,2,3,2][j%4]]*4;x[s:m]+=.05*np.exp(-q*16)*np.sin(2*np.pi*f*q)
        for j in range(8):
            s=i0+int(j*.5*sr);m=min(n,s+int(.2*sr))
            if s<n and j%2==0: q=np.arange(m-s)/sr;x[s:m]+=.28*np.exp(-q*18)*np.sin(2*np.pi*(48*q+4*(1-np.exp(-q*30))))
            if s<n: q=np.arange(m-s)/sr;x[s:m]+=.02*np.exp(-q*70)*rng.standard_normal(m-s)
    for c in cuts:
        s=int(max(0,c-.25)*sr);m=min(n,s+int(.5*sr));q=np.arange(m-s)/sr;x[s:m]+=.05*np.sin(np.pi*q/.5)*rng.standard_normal(m-s)
    return x
def build(l,out,shots=None):
    v=pickle.load(open('v.pkl','rb'));sc=[]
    for id,h,n in story.S:
        a=v.get((l,id));d=len(a)/48000+.65 if a is not None else max(3.6,len(n[l])/14.5+.7)
        if id=='end': d+=1.3
        sc.append((id,h[l],n[l],round(d*F)/F,a))
    tot=sum(s[3] for s in sc);sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);p=P(c)
    def frame(i,t):
        id,h,n,d,a=sc[i];c.identity_matrix();scene(p,id,t,d,l);headline(p,h,t,id=='end');vd=len(a)/48000+.25 if a is not None else d
        caption(p,n,t-.15,vd);p.tx(L['src'][l],540,1765,24,'#FFFFFF',False,a=.65)
        f=max(0,1-t/.15) if i else 0
        if f: c.set_source_rgba(0,0,0,f);c.paint()
    if shots:
        O=cairo.ImageSurface(cairo.FORMAT_RGB24,270*8,480*2);oc=cairo.Context(O)
        for i in range(8):
            for r,q in enumerate((.35,.85)):
                frame(i,sc[i][3]*q);oc.save();oc.translate(i*270,r*480);oc.scale(.25,.25);oc.set_source_surface(sf);oc.paint();oc.restore()
        O.write_to_png(shots);print(l,tot);return
    n=int(tot*48000);vo=np.zeros(n);x=0;cuts=[]
    for s in sc:
        if s[4] is not None: i=int((x+.15)*48000);m=min(n,i+len(s[4]));vo[i:m]+=s[4][:m-i]
        x+=s[3];cuts.append(x)
    mu=music(n,cuts[:-1])
    if np.any(vo):
        vo*=.6/np.abs(vo).max();e=np.convolve(np.abs(vo)[::480],np.ones(30)/30,'same');e=np.interp(np.arange(n)/480,np.arange(len(e)),e);mu*=1-.6*np.minimum(1,e/.03)
    mix=vo+mu*.8;fo=np.ones(n);fo[-38400:]=np.linspace(1,0,38400);mix*=fo;mix*=.9/np.abs(mix).max()
    w=wave.open(out+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((mix*32767).astype('<i2').tobytes());w.close()
    pr=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -i {out}.wav -af acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-13.7:TP=-1.5:LRA=7,aresample=48000 -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -ac 2 -movflags +faststart -shortest {out}'.split(),stdin=subprocess.PIPE)
    for i,s in enumerate(sc):
        for f in range(round(s[3]*F)): frame(i,f/F);sf.flush();pr.stdin.write(sf.get_data())
    pr.stdin.close();print(l,tot,pr.wait())
# Other stories: put story.py + scenes.py in their own folder; scenes.py imports film and replaces film.scene, film.L['src'], film.music
if __name__=='__main__': build(sys.argv[1],f'bank-{sys.argv[1]}.mp4',sys.argv[2] if len(sys.argv)>2 else None)
