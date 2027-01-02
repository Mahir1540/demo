# Story (T): home cake baker Lalə. The 10th "Neçəyədir?" for the same cake, the cake burns while she types
import ku,math,random,sys
from ku import person,bubble,pill,confetti,k,ez,W,H
L=dict(skin='#EFBE95',hair='#1F1A2E',style='none',top='#7FD0C7',apron='#FFFFFF',pocket='#FF8FB1',iris='#5A3A8A',neck='#CF9A70')
def lale(p,x,y,s,m,t,**a):
    q=y+7*math.sin(t*2.3+x)
    for i in(-1,1):   # braids
        for j in range(5): p.ci(x+i*(196+6*math.sin(t*3+j))*s,q+(70+j*62)*s,(44-3*j)*s,L['hair'])
        p.rr(x+i*196*s-26*s,q+345*s,52*s,24*s,10*s,'#FF4F81')
    person(p,x,y,s,m,t,L,**a)
    c=p.c;c.save();c.translate(x,q);c.scale(s,s);c.rotate(.035*math.sin(t*1.7+x*.01))
    p.path([(-196,-30),(-190,-120,-90,-128,0,-116),(90,-128,190,-120,196,-30),(206,-250,-206,-250,-196,-30)],L['hair'])
    p.path([(-186,-96),(-170,-262,170,-262,186,-96),(90,-150,-90,-150,-186,-96)],'#FF4F81')
    for a,b in((-110,-165),(-50,-195),(20,-170),(80,-198),(128,-152)): p.ci(a,b,12,'#FFFFFF')
    p.path([(150,-170),(200,-250,262,-230,240,-176),(262,-130,210,-110,160,-150)],'#E0336A');p.ci(158,-162,22,'#FF4F81')
    c.restore()
def cake(p,f='#FFB3CF',g='#FFFFFF',top='berry',burnt=False):
    a,b,w=(f,g,'#C98B52') if not burnt else ('#4A2C22','#2E1A15','#3A221A')
    p.el(0,98,124,20,'#DCE3EE');p.rr(-100,10,200,86,16,a);p.rr(-72,-60,144,76,14,a)
    for x0,y0,n,z in((-100,10,5,200),(-72,-60,4,144)):
        for i in range(n): ww=z/n;p.rr(x0+i*ww+2,y0-4,ww-4,26+14*(i%2),12,b)
    if top=='berry':
        for i in(-1,0,1): p.ci(i*36,-72,17,'#E0263C');p.ci(i*36-5,-77,5,'#FFC2CB')
    elif top=='choco':
        for i in(-1,0,1): p.rr(i*40-10,-100,20,40,6,'#5B2E17')
    elif top=='lemon':
        for i in(-1,0,1): p.ci(i*38,-72,18,'#FFD60A');p.ci(i*38,-72,11,'#FFF1A0')
    elif top=='candle':
        for i in(-1,0,1): p.rr(i*36-5,-108,10,46,4,('#4CC3FF','#FF5C8A','#7ED957')[i+1]);p.el(i*36,-118,8,13,'#FFB020')
CK=[('Giləmeyvəli','45 AZN',lambda p:cake(p)),('Şokoladlı','50 AZN',lambda p:cake(p,'#8A4B2A','#F6D9B8','choco')),('Limonlu','40 AZN',lambda p:cake(p,'#FFF0B0','#FFFFFF','lemon')),('Ad günü tortu','55 AZN',lambda p:cake(p,'#9CD8FF','#FFFFFF','candle'))]
def sprk(p,t,cs=('#FFFFFF','#FFD60A','#FF86B3'),n=26,a=.5):
    r=random.Random(6)
    for i in range(n): v=r.uniform(40,110);p.grp((r.random()*W+40*math.sin(t+i))%W,(r.random()*H+t*v)%H,1,lambda:p.rr(-16,-5,32,10,5,cs[i%len(cs)],a),i+t)
def s1(p,t,d):
    p.bg('#FFE3EC','#FF9DBE')
    # the chat fills the screen: one cake photo, the same question piling up
    p.rr(40,540,1000,1340,54,'#000000',.1);p.rr(40,528,1000,1400,54,'#FFF7FA')
    p.rr(64,552,500,410,40,'#FFFFFF');p.rr(64,552,500,410,40,'#FFC7D9',.55);p.grp(314,770,1.75,lambda:cake(p),.02*math.sin(t*5))
    q=[('#4C7DFF',-9),('#2EB872',-9),('#FFB020',-9),('#7A4FBF',.15),('#E54B73',.75),('#17A2B8',1.35)]
    sh=ez((t-.75)/.25)+ez((t-1.35)/.25)
    n=7+(t>.15)+(t>.75)+(t>1.35);b=max([0]+[1-(t-a)/.3 for a in(.15,.75,1.35) if a<=t<a+.3])
    lale(p,812,1590+4*math.sin(t*30)*b,1.12+.06*b,'shock',t,look=-1.4)
    c=p.c;c.save();c.new_path();c.rectangle(40,975,1000,960);c.clip()
    for i,(co,a) in enumerate(q):
        y=1050+i*128-128*sh
        if y>930: bubble(p,(310,370)[i%2]+(6*math.sin(t*40) if 0<t-a<.35 else 0),y,k(t,a,.25),'«Neçəyədir?»',None,co,f='#FFFFFF' if i<5 else '#FFE08A',w=490,z=46)
    c.restore()
    def bd():
        for j in range(2): u=(t*.9+j*.5)%1;p.ci(0,0,170+80*u,'#FF2D46',.3*(1-u))
        p.ci(5,12,176,'#000000',.2);p.ci(0,0,176,'#FFFFFF');p.ci(0,0,158,'#FF2D46');p.tx(str(n),0,-20,190,'#FFFFFF',mw=250);p.tx('dəfə',0,92,48,'#FFFFFF')
    p.grp(808,770,1+.22*b+.03*math.sin(t*7),bd,.06*math.sin(t*15));ku.tag(p)
def kitchen(p,a,b,w='#FFFFFF'):
    p.bg(a,b)
    for i in range(7):
        for j in range(8): p.rr(i*160-20+(j%2)*-40,560+j*124,150,114,12,w,.14)
def dough(p,x,y,s,t):
    p.grp(x,y,s,lambda:p.path([(-190,30),(-200,-60+10*math.sin(t*9),-90,-110,0,-96),(110,-112-10*math.sin(t*9),205,-50,190,30),(120,62,-120,62,-190,30)],'#FFEBC4'))
def tel(p,x,y,s,t,n,smear=0,rot=0):
    def d():
        p.rr(-132,-225,264,450,42,'#0B0E1C');p.rr(-114,-205,228,410,30,'#EAF2FF')
        for j in range(4): p.rr(-94,-160+j*82,188,62,18,'#FFFFFF');p.tx('Neçəyədir?',0,-129+j*82,27,'#161A2C')
        if smear>0:
            for a,b,r in((-30,20,58),(40,60,46),(10,-40,40),(-60,80,30)): p.ci(a,b,r*min(1,smear),'#FFEBC4')
            p.ci(-38,8,16*min(1,smear),'#FFFFFF',.7)
        p.ci(118,-205,62,'#FF2D46');p.tx(str(n),118,-205,68,'#FFFFFF')
    p.grp(x,y,s,d,rot)
def s2(p,t,d):
    kitchen(p,'#8AD9F2','#2E93C9')
    tp=1.5;u=ez((t-.9)/.55)*(1-ez((t-2.0)/.4));hx,hy=245+215*u,470-10*u
    lale(p,430,1020,1.02,'worry' if t<tp else 'shock',t,look=1,arms=[((-215,420),(-175,500+16*math.sin(t*9)*(u<.1)))])
    p.rr(-20,1560,W+40,400,0,'#B86B3A');p.rr(-20,1560,W+40,28,0,'#DB8C55');p.el(330,1560,250,34,'#FFFFFF',.55)
    dough(p,330,1530,1.05,t)
    tel(p,860,1420,1.0,t,10 if t<1.1 else 11,(t-tp)/.2,.06+.05*math.sin(t*34)*(1 if t<tp else 0))
    # doughy right hand reaches the phone
    a=(430+215*1.02,1020+420*1.02);b=(430+185+240*u,1500-60*u)
    c=p.c;c.new_path();c.move_to(*a);c.curve_to(a[0]+50,a[1]+40,b[0]-10,b[1]+30,*b);c.set_line_width(84);c.set_line_cap(1);p.col(L['top']);c.stroke()
    p.ci(*b,50,L['skin'])
    for i,(x,y,r) in enumerate(((-20,-30,30),(22,-22,32),(32,16,26),(-26,18,28),(0,0,34))): p.ci(b[0]+x,b[1]+y,r,'#FFEBC4')
    p.ci(430-180,1020+500*1.02,0,'#FFEBC4')
    if t>tp: pill(p,540,1735,k(t,tp+.1),'Ekran da xəmir oldu','#FFD60A','#15172B',w=700,h=108,z=50)
    ku.tag(p)
def smoke(p,x,y,t,n=16,c='#4A4350',sp=150):
    r=random.Random(2)
    for i in range(n): v=(t*.55+r.random())%1;p.ci(x+r.uniform(-sp,sp)*(.5+v)+30*math.sin(t*2+i),y-620*v,38+85*v,c,.5*(1-v)*min(1,t*2+.4))
def s3(p,t,d):
    fl=.5+.5*math.sin(t*10);kitchen(p,'#FF9A5C','#C9382B')
    p.rr(-20,1660,W+40,300,0,'#7A2418')
    # oven
    p.rr(56,930,600,740,40,'#39415C');p.rr(56,930,600,120,40,'#4A5475');[p.ci(140+i*95,990,26,'#D9DEEA') for i in range(3)];p.rr(440,962,180,56,14,'#1A0F12');p.tx('00:00',530,990,38,'#FF5A4A' if int(t*5)%2 else '#7A2A22')
    p.rr(96,1080,520,470,30,'#1A0F12');p.rr(114,1098,484,434,22,'#FF7A1A',.55+.35*fl);p.rr(96,1440,520,10,4,'#8A93AD');p.rr(146,1580,420,26,13,'#D9DEEA')
    p.grp(356,1330,1.6,lambda:cake(p,burnt=True,top=''));smoke(p,356,1260,t)
    lale(p,830,1180+(14*abs(math.sin(t*9)) if t<1 else 0),.98,'shock',t,look=-1.6,arms=[((-215,420),(-205,150+10*math.sin(t*14))),((215,420),(205,150-10*math.sin(t*14)))])
    smoke(p,420,1000,t+.5,8,'#6B6270',260)
    bubble(p,700,600,k(t,.9,.3),'«Alo? Neçəyədir?»','Müştəri · indi','#4C7DFF',w=640,z=44)
    pill(p,540,1740,k(t,1.5),'Tort da getdi, sifariş də','#FF2D46','#FFFFFF',w=780,h=110,z=50);ku.tag(p)
def s4(p,t,d):
    p.bg('#C3B2FF','#7C5CE0');sprk(p,t)
    ku.phone(p,540,1115,1.06,'Lalənin tortları','#E0336A',[(n,pr,(lambda f:lambda:p.grp(0,8,.84,lambda:f(p)))(fn)) for n,pr,fn in CK],t,'sizin adınız.az',t0=.05)
    for i in range(4):
        u=(t-.45-i*.22)/.45
        if 0<u<1: p.arc(540+(-142+284*(i%2))*1.06,1115+(-42+296*(i//2))*1.06,40+70*u,0,7,'#FFD60A',10*(1-u)+1)
    pill(p,540,1755,k(t,1.5),'Müştəri soruşmadan seçir','#FFD60A','#15172B',w=800,h=110,z=50);ku.tag(p)
def s5(p,t,d):
    kitchen(p,'#FFD3E0','#F27AA5');sprk(p,t,('#FFFFFF','#FFD60A','#7FD0C7'))
    lale(p,540,960,1.0,'happy',t,arms=[((-215,420),(-235,330)),((215,420),(150+40*math.sin(t*6),395))],look=0)
    p.rr(-20,1600,W+40,360,0,'#B8376A');p.rr(-20,1600,W+40,28,0,'#E0598D')
    p.grp(540,1475,1.5,lambda:cake(p,top=''))
    for i in range(3):
        u=(t-.3-i*.4)/.3
        if u>0: y=1475-72*1.5-300*(1-min(1,u)**2);p.ci(540+(i-1)*54,y,26,'#E0263C');p.ci(532+(i-1)*54,y-8,7,'#FFC2CB')
    bx=540+(150+40*math.sin(t*6));p.poly([(bx-36,1290),(bx+36,1290),(bx-14,1385)],'#FFFFFF');p.ci(bx,960+395,46,L['skin'])
    bubble(p,540,600,k(t,.5),'Yeni sifariş: Limonlu, 40 AZN','WhatsApp · saytdan','#25C866','#DDFBE8',w=880,z=44);confetti(p,t-.7,540,1000,3);ku.tag(p)
def deco(p,t):
    for i in range(4): p.grp(160+i*253,1450-22*abs(math.sin(t*3+i*.8)),k(t,.9+i*.12)*.95,lambda:CK[i][2](p))
S=[(2.9,'Eyni tort. 10-cu dəfə:\n«Neçəyədir?»',s1),(3.2,'Lalənin əlləri\nxəmirdədir',s2),(3.3,'Cavab yazana qədər\ntort yandı',s3),(3.5,'Qiymət şəklin\naltında olsa…',s4),(2.5,'Lalə rahat\ntort bəzəyir',s5),(3.6,'Tort bişirən\ndostunuz var?',ku.endcard2('#A02560','#35103A','T',deco))]
if __name__=='__main__': ku.build(S,sys.argv[1],None,hits=(.15,.75,1.35,4.4,7.0,9.5,9.7,9.9,10.1,11.7,13.4,16.0),wipe='#FFFFFF',shots=sys.argv[2] if len(sys.argv)>2 else None,times=(.03,.5,.95),key=7,bpm=126,seed=15)
