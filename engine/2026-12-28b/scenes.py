# Harrison Okene, tug Jascon-4. run here: python3 scenes.py en out.mp4 | python3 scenes.py en - sheet.png
import sys,os; sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import kit,film,math,random,numpy as np,cairo
from kit import cut,zoom
from film import W,H,ez,pop,rgb
SKIN='#8D5B3C';SKD='#74472D';HAIR='#1C1310';OR='#FF7A1A';YE='#FFD23F';SEA='#0E5E7A';TEAL='#1B8A9A'
SRC={'en':'True story · Sources: AP, Live Science, ABC News','tr':'Gerçek hikâye · Kaynak: AP, Live Science, ABC News','az':'Real hadisə · Mənbə: AP, Live Science, ABC News'}
L={'knock':{'en':'KNOCK!','tr':'TAK!','az':'TAQ!'},'nobody':{'en':'All thought lost','tr':'Öldü sanılıyor','az':'Onu ölmüş sayırlar'},
'm':{'en':'30 m','tr':'30 m','az':'30 m'},'h':{'en':'1.2 m of air','tr':'1,2 m hava','az':'1,2 m hava'},
'bad':{'en':'CO₂ rising','tr':'CO₂ artıyor','az':'CO₂ artır'},'o':{'en':'Oxygen falling','tr':'Oksijen azalıyor','az':'Oksigen azalır'},
'alive':{'en':'ALIVE!','tr':'YAŞIYOR!','az':'SAĞDIR!'},'no':{'en':'Too fast = deadly','tr':'Hızlı çıkış = ölüm','az':'Sürətli çıxış = ölüm'},
'press':{'en':'PRESSURE','tr':'BASINÇ','az':'TƏZYİQ'},'never':{'en':'Never again!','tr':'Bir daha asla!','az':'Bir daha heç vaxt!'},'el':{'en':'11 lost','tr':'11 kayıp','az':'11 itki'}}
R=random.Random
def glow(p,x,y,r,f,a=.5):
    g=cairo.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*rgb(f),a);g.add_color_stop_rgba(1,*rgb(f),0);p.c.set_source(g);p.c.new_path();p.c.arc(x,y,r,0,7);p.c.fill()
def bubbles(p,t,x,y,n=8,sp=160,w=60,seed=1,f='#CFF6FF',top=500):
    r=R(seed)
    for i in range(n):
        u=(t*sp*(.7+.6*r.random())+r.random()*900)%900;xx=x+r.uniform(-w,w)+14*math.sin(t*3+i);yy=y-u
        if yy>top: p.arc(xx,yy,r.uniform(7,20),0,6.3,f,4);p.ci(xx-4,yy-4,3,f)
def water(p,y,t,f='#2FA7C4',a=.55,amp=12,bot=H+40,line='#D8F7FF',x0=-60,x1=W+60):
    c=p.c;c.new_path();c.move_to(x0,bot);x=x0
    while x<=x1: c.line_to(x,y+amp*math.sin(x*.012+t*2.6)+amp*.5*math.sin(x*.027-t*3.4));x+=16
    c.line_to(x1,bot);c.close_path();p.col(f,a);c.fill()
    p.ln([(x,y+amp*math.sin(x*.012+t*2.6)+amp*.5*math.sin(x*.027-t*3.4)) for x in range(int(x0),int(x1)+1,20)],line,8,.85)
def label(p,x,y,k,txt,f='#FFFFFF',tc='#13202B',z=54,mw=700):
    p.font(z);w=min(mw,p.c.text_extents(txt).x_advance);p.at(x,y,k,lambda:(p.rr(-w/2-36,-54,w+72,108,34,f),p.tx(txt,0,0,z,tc,mw=mw)))
def face(p,mood,t,look=None):
    bl=(t%2.7)<.11;dx=62
    for q in(-1,1):
        x=q*dx
        if mood=='happy' or bl: p.arc(x,8,26,math.pi*1.1,math.pi*1.9,'#1A0F0B',10)
        else:
            r=46 if mood in('shock','worry') else 40;p.ci(x,0,r,'#FFFFFF');o=look if look is not None else 9*math.sin(t*1.3);p.ci(x+o,4,r*.52,'#24140D');p.ci(x+o+7,-5,r*.17,'#FFFFFF')
        d={'worry':-15,'shock':-6,'happy':-4,'calm':0,'sad':-17}[mood];p.ln([(x-32*q,-64+d),(x+32*q,-64-d)],HAIR,12)
    p.el(0,46,24,17,SKD)
    if mood=='shock': p.el(0,108,26,32,'#5A1822');p.el(0,122,15,13,'#E2606C')
    elif mood in('worry','sad'): p.arc(0,128,32,math.pi*1.15,math.pi*1.85,'#5A1822',10)
    elif mood=='happy': c=p.c;c.new_path();c.arc(0,82,50,0,math.pi);c.close_path();p.col('#5A1822');c.fill();p.rr(-36,82,72,15,5,'#FFFFFF')
    else: p.ln([(-24,104),(24,104)],'#5A1822',10)
def headc(p,mood,t,hat=False,look=None):
    c=p.c;p.ci(-168,14,32,SKIN);p.ci(168,14,32,SKIN);p.ci(-168,14,16,SKD);p.ci(168,14,16,SKD);p.rr(-168,-178,336,370,158,SKIN)
    c.save();c.new_path();c.rectangle(-220,-240,440,138);c.clip();p.rr(-174,-190,348,370,162,HAIR);c.restore()
    for i in range(7): p.ci(-132+i*44,-104,25,HAIR)
    p.el(-108,58,26,16,'#D9705A',.5);p.el(108,58,26,16,'#D9705A',.5);face(p,mood,t,look)
    if hat:
        for x,y,r in((-90,-265,78),(0,-300,92),(90,-265,78)): p.ci(x,y,r,'#FFFFFF')
        p.rr(-135,-250,270,110,20,'#FFFFFF');p.rr(-140,-172,280,40,14,'#DDE6EC')
def cook(p,x,y,s,mood,t,out='vest',hat=False,arms=(),shiver=0,look=None):
    """x,y = middle of the face"""
    c=p.c;c.save();c.translate(x+shiver*5*math.sin(t*46),y+6*math.sin(t*2.1));c.scale(s,s);c.rotate(.03*math.sin(t*1.5))
    p.rr(-62,150,124,120,40,SKD)
    top={'vest':'#3E7CB1','tee':'#F4F1E8','blanket':'#D9433B'}[out]
    p.rr(-235,215,470,620,150,top)
    if out=='vest':
        p.rr(-190,212,150,520,50,OR);p.rr(40,212,150,520,50,OR);p.rr(-190,420,380,300,40,OR)
        for y0 in(470,590): p.rr(-190,y0,380,34,0,'#FFF3C9')
        p.rr(-34,412,68,46,10,'#2B2B33')
    if out=='tee':
        p.arc(0,214,72,0,math.pi,'#D5D0C2',12);p.rr(-120,420,240,420,30,'#3F9E7B');p.ln([(-110,430),(-90,240)],'#3F9E7B',18);p.ln([(110,430),(90,240)],'#3F9E7B',18)
    if out=='blanket': p.poly([(-60,215),(60,215),(0,420)],SKIN);p.ln([(-70,215),(0,430),(70,215)],'#A92B2A',26);[p.ln([(-210,480+i*90),(210,480+i*90)],'#F0776B',12) for i in range(3)]
    for a,b in arms: p.ln([a,((a[0]+b[0])/2+(26 if b[0]>a[0] else -26),(a[1]+b[1])/2+30),b],SKIN if out!='blanket' else top,60);p.ci(b[0],b[1],42,SKIN)
    headc(p,mood,t,hat,look);c.restore()
def diver(p,x,y,s,t,mood='calm',me=False,arm=None,rot=0,lamp=True,look=None,legs=True):
    c=p.c;c.save();c.translate(x,y+9*math.sin(t*1.8));c.rotate(rot+.03*math.sin(t*1.4));c.scale(s,s)
    suit='#2C3550';
    if legs:
        k=26*math.sin(t*4)
        for q in(-1,1): p.ln([(q*80,640),(q*95,900+q*k)],suit,100);p.poly([(q*95-60,900+q*k),(q*95+60,900+q*k),(q*95+q*20+95,1060+q*k),(q*95+q*20-95,1060+q*k)],YE)
    p.rr(-250,210,500,500,140,suit);p.rr(-250,430,500,34,0,YE);p.rr(-60,215,120,300,30,'#4B587F');p.ci(0,330,34,'#C9D3E8')
    p.rr(-300,250,80,330,36,'#F0F3F8');p.rr(220,250,80,330,36,'#F0F3F8')
    if arm: a,b=arm;p.ln([a,((a[0]+b[0])/2,(a[1]+b[1])/2+30),b],suit,84);p.ci(b[0],b[1],52,YE)
    p.ci(0,0,252,'#F2B51D');p.rr(-150,190,300,60,26,'#C98A0C');p.ci(0,0,206,'#C98A0C');p.ci(0,0,190,'#BDEBF5')
    c.save();c.new_path();c.arc(0,0,190,0,7);c.clip()
    if me: c.save();c.scale(.92,.92);headc(p,mood,t,False,look);c.restore()
    else:
        p.rr(-150,-160,300,360,140,'#EDB88F');p.rr(-160,-200,320,110,40,'#7A4A28');p.rr(-150,110,300,120,60,'#7A4A28')
        for q in(-1,1):
            r=46 if mood=='shock' else 36;p.ci(q*60,0,r,'#FFFFFF');p.ci(q*60+(look or 0),4,r*.5,'#2F5D50');p.ln([(q*60-30,-66-(14 if mood=='shock' else 0)),(q*60+30,-66-(14 if mood=='shock' else 0))],'#5A3218',11)
        if mood=='shock': p.el(0,120,26,30,'#5A1822')
        else: p.ln([(-22,100),(22,100)],'#5A1822',9)
    c.restore();p.arc(0,0,190,3.5,4.4,'#FFFFFF',12);p.ci(-205,-150,48,'#4B587F')
    if lamp: p.ci(-205,-150,32,'#FFF7C9')
    c.restore()
def tug(p,x,y,s,rot=0,hole=None,dark=0):
    """side view, bow right; hole = function drawn inside a cutaway"""
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    p.rr(-30,-330,14,130,4,'#6F7E8C');p.ci(-23,-335,12,'#FF5A4D')
    p.rr(-250,-210,90,200,14,YE);p.rr(-250,-180,90,34,0,'#26323D')
    p.rr(-150,-150,330,160,18,'#F5EEDD');p.rr(-90,-265,220,130,20,'#F5EEDD');p.rr(-110,-275,260,24,10,'#D9433B')
    for i in range(3): p.rr(-72+i*66,-232,50,60,8,'#7FD3E6')
    for i in range(4): p.ci(-105+i*78,-75,24,'#26323D');p.ci(-105+i*78,-75,17,'#7FD3E6')
    p.poly([(-400,-20),(330,-20),(430,-85),(370,130),(320,170),(-360,170),(-395,120)],'#D9433B');p.poly([(-386,95),(382,95),(370,130),(320,170),(-360,170),(-395,120)],'#7E2230')
    p.ln([(-400,-20),(330,-20),(430,-85)],'#FFE3C2',14)
    for i in range(7): p.ci(-330+i*105,38,34,'#26323D');p.ci(-330+i*105,38,15,'#D9433B')
    p.ci(-385,140,34,'#C9A13A')
    c.restore()
def deep(p,t,a='#0F6E8C',b='#04182B',floor=True,rays=True):
    p.bg(a,b)
    if rays:
        for i in range(5): x=120+i*230+30*math.sin(t*.5+i);p.poly([(x,-20),(x+90,-20),(x-90,1200),(x-330,1200)],'#BFF3FF',.05)
    if floor:
        p.el(300,1560,620,150,'#123B47');p.el(880,1580,560,170,'#0F333F');p.rr(-20,1560,W+40,500,0,'#0C2A35')
        for i,x in enumerate((60,130,950,1020)):
            p.ln([(x+16*math.sin(t*1.5+j*.7+i),1540-j*42) for j in range(6)],'#1F7A5E',16)
def fish(p,x,y,s,f,flip=1): c=p.c;c.save();c.translate(x,y);c.scale(s*flip,s);p.el(0,0,46,25,f);p.poly([(-38,0),(-76,-26),(-76,26)],f);p.ci(24,-6,6,'#0A1A24');c.restore()
def toilet(p,x,y,s,up=True):
    c=p.c;c.save();c.translate(x,y);c.scale(s,s if up else -s);p.rr(-100,-330,200,170,24,'#FFFFFF');p.rr(-100,-330,200,30,14,'#D4E2E8');p.ci(60,-280,12,'#9FB4BF')
    p.rr(-120,-160,240,46,22,'#E9F1F4');p.poly([(-110,-118),(110,-118),(56,0),(-56,0)],'#FFFFFF');p.rr(-80,-20,160,30,10,'#D4E2E8');c.restore()
def room(p,t,a='#5FA8A0',b='#2E6D74',wat=1130):
    """upside-down washroom: tiled floor and toilet are on the ceiling"""
    p.bg(a,b);p.rr(-20,-20,W+40,560,0,'#264A54')
    for i in range(10):
        for j in range(2): p.rr(i*120-40+(j%2)*60,430+j*56,112,48,6,'#3A6672')
    p.rr(-20,540,W+40,18,0,'#1C3A43');toilet(p,240,558,.85,False)
    p.rr(700,650,240,260,26,'#24535C');p.rr(722,672,196,216,18,'#0B2B38');p.ln([(760,850),(860,700)],'#2E6D74',12)
    for x in(560,600): p.ln([(x,558),(x,1500)],'#C98A4B' if x==560 else '#B4783C',16)
def flash(p,x,y,s,on,rot=0):
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if on: 
        g=cairo.LinearGradient(0,-60,0,-620);g.add_color_stop_rgba(0,1,.95,.6,.8);g.add_color_stop_rgba(1,1,.95,.6,0);c.set_source(g);c.new_path();[c.line_to(*q) for q in((-60,-60),(60,-60),(230,-620),(-230,-620))];c.fill()
    p.rr(-38,20,76,220,20,'#E0452F');p.rr(-62,-60,124,90,18,'#B5301F');p.rr(-54,-66,108,24,10,'#FFF6BF' if on else '#4A4F57');p.rr(-14,80,28,54,12,'#FFFFFF' if on else '#5B3530');c.restore()
def hand(p,x,y,s,rot,f,cuff=None,grip=0):
    """open hand pointing up"""
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p.rr(-62,60,124,900,40,cuff or f)
    if cuff: p.rr(-72,60,144,60,20,'#12161F')
    L_=[(-62,-150),(-21,-190),(21,-185),(60,-140)]
    for a,b in L_: p.ln([(a*.9,10),(a*1.1,b*(1-.45*grip))],f,40)
    p.ln([(60,60),(125,-20+40*grip)],f,42);p.rr(-82,-50,164,150,56,f);c.restore()
def scene(p,id,t,d,l):
    g=lambda k:L[k][l];c=p.c
    if id=='hook':
        i,u,n=cut(t,d,(.4,.72))
        if i==0:
            zoom(c,u/n,1,1.1,560,910);deep(p,t);fish(p,(t*70)%1300-100,640,.9,'#F2A03D');fish(p,1150-(t*50)%1300,560,.7,'#8ADBD0',-1)
            tug(p,540,1130,1.12,math.pi+.05);glow(p,560,920,420,'#FFE08A',.5)
            c.save();c.new_path();c.arc(560,910,238,0,7);c.clip();p.rr(300,650,520,520,0,'#5FA8A0');cook(p,560,880,.72,'shock',t);water(p,1005,t,a=.6);c.restore();p.arc(560,910,238,0,6.3,YE,18)
            p.ln([(110,520),(110,1300)],'#FFFFFF',8);[p.ln([(110,520+j*78),(110+(44 if j%5==0 else 24),520+j*78)],'#FFFFFF',8) for j in range(11)]
            label(p,190,1320,1,g('m'),YE,z=64)
            bubbles(p,t,860,1300,7)
        elif i==1:
            zoom(c,u/n,1,1.1);room(p,t);cook(p,540,900,1.05,'worry',t,look=22*math.sin(t*3));water(p,1150,t);bubbles(p,t,860,1500,5,top=1190)
        else:
            p.bg('#FFB37A','#FFE2B0');p.ci(800,640,110,'#FFF4CF');tug_y=880
            for x in(330,): p.rr(x-190,760,380,90,20,'#F5EEDD');p.rr(x-110,680,190,90,16,'#F5EEDD');p.poly([(x-280,850),(x+280,850),(x+220,940),(x-230,940)],'#2C6FA8')
            water(p,920+6*math.sin(t*2),t,'#0F6E8C',1);glow(p,740,1370,240,YE,.5);tug(p,740,1390,.38,math.pi+.05);bubbles(p,t,740,1330,5,top=960,w=30)
            label(p,540,1090,pop((u-.1)/.35),g('nobody'))
    elif id=='flip':
        i,u,n=cut(t,d,(.27,.62))
        if i==0:
            p.bg('#141B3A','#2C3E66');r=R(5);p.ci(840,600,70,'#F4EBC2',.8)
            [p.ln([(x,y),(x-22,y+60)],'#9DB6DD',5,.5) for x,y in(((r.random()*1200+t*-300)%1200,(r.random()*1500+t*1500)%1500) for _ in range(50))]
            water(p,1080,t*1.2,'#1D4E79',1,50);tug(p,540,1060+30*math.sin(t*3),.95,-.12+.28*math.sin(t*2.6))
            water(p,1190,t*1.6+2,'#123A5E',1,60)
            q=u/n;c.new_path();x=1250-760*q;c.move_to(1300,1500);c.line_to(x-40,1500);c.curve_to(x+120,1200,x+120,860,x-90,720);c.curve_to(x+230,640,1200,760,1300,900);c.close_path();p.col('#2E86B5');c.fill()
            for j in range(6): p.ci(x-90+j*46,722-14*math.sin(j)+j*2,34,'#E6F8FF')
        elif i==1:
            c.translate(540,960);c.rotate(.9*ez(u/n)**2+.05*math.sin(t*9));c.scale(1.45,1.45);c.translate(-540,-960)
            p.rr(-900,-900,2900,3900,0,'#8FD0C8');[p.rr(-900+a*150,-900+b*150,140,140,8,'#A5DDD6') for a in range(19) for b in range(15)];p.rr(-900,1290,2900,1500,0,'#3A6672')
            toilet(p,540,1300,1.15);cook(p,540,850,.72,'shock',t,'tee',True,arms=[((-200,330),(-330,120)),((200,330),(330,120))])
            for j in range(5): a=u*3+j;p.rr(200+j*160+60*math.sin(a),760+50*math.cos(a*1.3),44,60,10,'#FFFFFF')
        else:
            q=u/n;deep(p,t);p.poly([(200,-20),(880,-20),(700,900),(380,900)],'#BFF3FF',.08);tug(p,540,760+520*ez(q),1.0,.6+(math.pi+.05-.6)*ez(q*1.2));bubbles(p,t,540,1150,22,420,300,seed=3)
    elif id=='air':
        i,u,n=cut(t,d,(.3,.62));q=u/n
        if i==0:
            zoom(c,q,1.06,1.18);p.bg('#D7B98A','#8F6B49')
            for j in range(3): x=140+j*330;p.rr(x,620,210,900,18,'#6E4A33');p.ci(x+176,1050,14,YE)
            p.rr(-20,520,W+40,40,0,'#6E4A33')
            y=1350-560*q;water(p,y,t*3,'#2FA7C4',.9,46)
            for j,(x,f) in enumerate(((200,'#E0452F'),(520,'#FFFFFF'),(820,YE))): c.save();c.translate(x+60*math.sin(t*3+j),y-6+18*math.sin(t*5+j));c.rotate(.5*math.sin(t*4+j));p.rr(-60,-40,120,80,18,f);p.arc(76,0,24,-1.4,1.4,f,12);c.restore()
            for j in range(9): p.ci((t*900+j*140)%1300-100,y-20-30*abs(math.sin(t*8+j)),20,'#E6F8FF')
        elif i==1:
            room(p,t);y=1560-410*ez(q*1.3);cook(p,540,880,1.0,'shock' if q<.65 else 'worry',t,look=0);water(p,y,t*2,a=.62,amp=22*(1-q)+8);bubbles(p,t,300,1500,8,seed=4,top=y+30)
        else:
            zoom(c,q,1,1.05);room(p,t);cook(p,430,890,.98,'calm',t,look=20);water(p,1150,t,a=.62)
            k=ez(u/.4);p.ln([(880,860-270*k),(880,860+270*k)],YE,14);p.poly([(850,600+270*(1-k)),(910,600+270*(1-k)),(880,560+270*(1-k))],YE);p.poly([(850,1120-270*(1-k)),(910,1120-270*(1-k)),(880,1160-270*(1-k))],YE)
            label(p,790,1040,pop((u-.2)/.35),g('h'),YE,z=52)
    elif id=='dark':
        i,u,n=cut(t,d,(.27,.76));q=u/n
        if i==0:
            room(p,t,'#1E4650','#0E2A36');cook(p,540,900,1.02,'worry',t,shiver=1);water(p,1150,t,'#0F4A63',.7);p.rr(-20,-20,W+40,H+40,0,'#020812',.62)
            for j in range(3): v=(u*.7+j*.33)%1;p.el(660+90*v,1000-60*v,30+50*v,18+26*v,'#E6F8FF',.3*(1-v))
            for j in range(9): x=80+j*115;y=600+60*math.sin(j*2.1)+((t*60+j*50)%700);p.tx('❄',x,y,44,'#BFEFFF',a=.5)
        elif i==1:
            p.bg('#101A30','#050A14');o1=q<.6 or(q<.7 and int(t*14)%2);o2=q<.82 or(q<.93 and int(t*14)%2)
            if o1: glow(p,330,900,380,'#FFE58A',.35)
            if o2: glow(p,750,900,380,'#FFE58A',.35)
            flash(p,330,1120,1.15,o1,-.08);flash(p,750,1120,1.15,o2,.08)
        else:
            p.bg('#03060C','#010204');glow(p,540,930,420,'#1B3A55',.25);bl=(t%1.6)<.13
            for x in(455,625):
                if bl: p.ln([(x-44,940),(x+44,940)],'#FFFFFF',9)
                else: p.ci(x,930,60,'#FFFFFF');p.ci(x+18*math.sin(t*2),936,31,'#24140D');p.ci(x+18*math.sin(t*2)+9,922,10,'#FFFFFF')
    elif id=='breath':
        i,u,n=cut(t,d,(.28,.54,.78));q=u/n
        if i==0:
            zoom(c,q,1,1.06);room(p,t,'#2F6D72','#16404C');k=ez(u/.5)
            for j in range(3): y=1160-j*52-(1-k)*400*(j+1);p.rr(190+j*18,y,700-j*36,46,12,('#C98A4B','#E2B075','#C98A4B')[j])
            water(p,1190,t,'#1B7F9C',.75);cook(p,540,760,.62,'worry',t,arms=[((-200,330),(-300,470)),((200,330),(300,470))])
        elif i==1:
            room(p,t,'#2F6D72','#16404C');p.rr(120,1090,840,130,34,'#F4F1E8');[p.rr(140+j*104,1100,52,110,10,'#7FB2D9') for j in range(8)];cook(p,540,790,.78,'sad',t);p.rr(120,1180,840,60,20,'#D5D0C2');water(p,1210,t,'#1B7F9C',.8)
        elif i==2:
            p.bg('#4B7A4A','#1F3A2B');cook(p,540,960,1.15,'worry',t)
            for j in range(10): v=(t*.35+j*.1)%1;a=j*2.4;p.ci(540+math.cos(a)*(120+420*v),1060-420*v+60*math.sin(a),20+50*v,'#C9E07A',.45*(1-v))
        else:
            p.bg('#3C6340','#17301F')
            for j,(k,f,v) in enumerate((('o','#4CC3FF',.8-.6*ez(q*1.2)),('bad','#FF5A4D',.15+.7*ez(q*1.2)))):
                y=740+j*330;p.rr(110,y,860,110,55,'#0C1A12');p.rr(122,y+12,max(90,836*v),86,43,f);p.tx(g(k),540,y-56,58,'#FFFFFF')
    elif id=='hammer':
        i,u,n=cut(t,d,(.42,.68));q=u/n
        if i==0:
            room(p,t,'#1E4650','#0E2A36');cook(p,470,900,1.02,'sad' if u<.5 else 'shock',t,look=24);water(p,1150,t,'#0F4A63',.75);p.rr(-20,-20,W+40,H+40,0,'#020812',.35)
            if u>.5:
                for j in range(3): v=((u-.5)*1.6+j*.33)%1;p.arc(1060,820,120+420*v,math.pi*.75,math.pi*1.25,YE,14)
                for j,(x,y) in enumerate(((760,650),(850,1040))): label(p,x,y,pop((u-.55-j*.5)/.25),g('knock'),YE,z=60)
        elif i==1:
            deep(p,t);tug(p,560,1370,.8,math.pi+.05)
            for j,x in enumerate((330,740)):
                y=560+260*ez(q)+j*70;p.ln([(x,y-60),(x+20,-20)],YE,7);p.poly([(x-30,y+40),(x+50,y+40),(x+190,y+560),(x-150,y+560)],'#FFF3B0',.16);diver(p,x,y,.33,t+j)
            bubbles(p,t,330,640,6);bubbles(p,t,740,700,6,seed=8)
        else:
            zoom(c,q,1,1.1);p.bg('#0A2A3A','#03101A');p.poly([(330,760),(330,860),(1300,1500),(1300,500)],'#FFF3B0',.18)
            diver(p,480,960,1.0,t,look=16);bubbles(p,t,250,900,8);p.rr(-20,-20,70,2000,0,'#0C1A22');p.rr(1010,-20,90,2000,0,'#0C1A22')
    elif id=='hand':
        i,u,n=cut(t,d,(.34,.64,.81));q=u/n
        if i==0:
            p.bg('#06202E','#020A12');p.poly([(200,800),(200,900),(1200,1420),(1200,640)],'#FFF3B0',.3);hand(p,800,1160-60*ez(q),1.0,-.15,SKIN);diver(p,170,980,.75,t,look=22)
            water(p,1420,t,'#0B3A50',.8)
        elif i==1:
            zoom(c,q,1,1.1);p.bg('#0B2F40','#031019');glow(p,560,960,560,'#FFF3B0',.35)
            hand(p,800-40*q,1040,1.35,-.75,SKIN);hand(p,190+130*ez(q),1010,1.35,.75,YE,'#2C3550')
        elif i==2:
            s=8*math.sin(t*60)*(1-min(1,u*2));c.translate(s,0);p.bg('#FF5A3C','#8E1230')
            for j in range(18): a=j*math.pi/9+.1*t;p.poly([(540,960),(540+1500*math.cos(a),960+1500*math.sin(a)),(540+1500*math.cos(a+.17),960+1500*math.sin(a+.17))],'#FFD23F',.28)
            hand(p,430,1050,1.5,.85,YE,'#2C3550',.3);hand(p,640,1010,1.5,-.8,SKIN,None,1)
        else:
            p.bg('#1B7F9C','#0A3348');glow(p,540,900,700,'#FFF3B0',.4);diver(p,290,900,.72,t,'shock',look=16);cook(p,765,960,.82,'happy',t);water(p,1230,t,a=.6);label(p,540,590,pop(u/.3),g('alive'),YE,z=84)
    elif id=='chamber':
        i,u,n=cut(t,d,(.26,.6,.8));q=u/n
        if i==0:
            deep(p,t,'#3FB6CF','#04182B',False);diver(p,330,1140,.5,t);cook(p,730,1130,.62,'happy',t);water(p,1390,t,'#0A3348',.7,4,line='#0A3348')
            y=1000-420*ez(q);p.ln([(540,1300),(540,y+40)],YE,26);p.poly([(480,y+60),(600,y+60),(540,y-30)],YE)
        elif i==1:
            p.bg('#C72B3E','#4A0C22');p.at(540,860,pop(u/.3),lambda:(p.ci(0,0,250,'#FFFFFF'),p.ci(0,0,205,'#C72B3E'),p.ln([(0,130),(0,-60)],'#FFFFFF',40),p.poly([(-90,-30),(90,-30),(0,-150)],'#FFFFFF'),p.ln([(-150,-150),(150,150)],'#FFFFFF',44)))
            label(p,540,1240,pop((u-.35)/.3),g('no'),z=60,mw=820)
        elif i==2:
            zoom(c,q,1,1.06);p.bg('#F6C667','#D98B3A');p.rr(60,1330,960,40,10,'#7A4A28');p.rr(200,1330,80,200,10,'#7A4A28');p.rr(800,1330,80,200,10,'#7A4A28')
            p.rr(40,640,1000,700,330,'#F4F7FA');p.rr(40,1180,1000,60,0,'#D4DDE6',.8);p.rr(300,640,26,700,0,'#B8C5D1');p.rr(760,640,26,700,0,'#B8C5D1')
            p.ci(543,970,245,'#8796A5');c.save();c.new_path();c.arc(543,970,205,0,7);c.clip();p.bg('#FFE9B8','#F2B26B');cook(p,543,960,.72,'calm',t,'blanket');c.restore()
            for j in range(10): a=j*math.pi/5;p.ci(543+225*math.cos(a),970+225*math.sin(a),11,'#F4F7FA')
            p.ci(890,960,56,'#8796A5');p.ci(890,960,40,'#5FD0E6');p.ci(180,960,56,'#8796A5');p.ci(180,960,40,'#5FD0E6')
        else:
            v=(q*2.0)%1;nt=int(q*4)%2;p.bg('#1C2350' if nt else '#7CCBEA','#3A3F7A' if nt else '#D9F2FA')
            w=(q*4)%1;p.ci(80+920*w,640-90*math.sin(math.pi*w),70,'#F4EBC2' if nt else YE)
            p.ci(540,1060,310,'#2C3550');p.ci(540,1060,272,'#FFFFFF')
            for j in range(11): a=math.pi*.8+j*math.pi*.14;p.ln([(540+215*math.cos(a),1060+215*math.sin(a)),(540+250*math.cos(a),1060+250*math.sin(a))],'#2C3550',10)
            a=math.pi*(2.2-1.3*q);p.ln([(540,1060),(540+190*math.cos(a),1060+190*math.sin(a))],'#E0452F',20);p.ci(540,1060,30,'#2C3550');p.tx(g('press'),540,1210,54,'#2C3550')
    else:
        i,u,n=cut(t,d,(.29,.68));q=u/n
        if i==0:
            p.bg('#2A1E4F','#E98B6A');film.stars(p,t);p.ci(540,1130,130,'#FFD9A0');water(p,1130,t*.6,'#1D3A66',1,8,line='#8FA8D8')
            for j in range(11): x=130+(j%6)*165+(80 if j>5 else 0);y=1200+(110 if j>5 else 0)+7*math.sin(t*2+j);glow(p,x,y-26,95,'#FFD27A',.55);p.rr(x-30,y-52,60,64,14,'#FFE9B0');p.el(x,y-20,10,18,'#FF8A3C');p.rr(x-38,y+8,76,14,6,'#6E4A33')
        elif i==1:
            p.bg('#8FD8F0','#F7E3B0');p.ci(860,610,80,YE);water(p,960,t,'#2FA7C4',1,14,bot=1250);p.rr(-20,1200,W+40,900,0,'#EFCB86');p.el(200,1215,400,40,'#EFCB86');p.el(850,1210,420,36,'#EFCB86')
            cook(p,540,1040,.92,'worry',t,'tee',True,look=0);label(p,540,630,pop((u-.5)/.35),g('never'),'#C72B3E','#FFFFFF',z=60)
        else:
            zoom(c,q,1,1.05);deep(p,t,'#23A6C4','#0A3A52');fish(p,(u*200)%1300-60,640,1,'#F2A03D');fish(p,1100-(u*150)%1300,1330,.9,'#FF8FA3',-1);fish(p,1000-(u*110)%1300,560,.7,'#8ADBD0',-1)
            p.ln([(560,760),(700,300),(640,-20)],YE,10);diver(p,540,930,.95,t,'happy',True,arm=((220,330),(370,130+30*math.sin(t*6))));bubbles(p,t,270,860,9)
def music(n,st):
    """deep-sea tension: drone, sonar ping, heartbeat; hammer blows and a warm last part; loops into its start"""
    sr=48000;x=np.zeros(n);rng=np.random.default_rng(3);N=lambda m:440*2**((m-69)/12)
    def add(s,y,a):
        i=int(s*sr)
        if i<n and i>=0: m=min(n,i+len(y));x[i:m]+=a*y[:m-i]
    def T(dur): return np.arange(int(dur*sr))/sr
    tot=n/sr;warm=st['end'][0];b=0;s=0
    ch=[(38,50,57,62,65),(34,46,53,58,62),(31,43,50,55,58),(33,45,52,57,61)];wc=[(41,53,57,60,65),(36,48,55,60,64),(38,50,57,62,65),(34,46,53,58,62)]
    while s<tot:
        q=T(3.3);e=np.minimum(1,q/.5)*np.minimum(1,(3.3-q)/.5);y=0;C=(wc if s>=warm-.5 else ch)[b%4]
        for m in C[:4]: f=N(m);y=y+np.sin(2*np.pi*f*q)+.45*np.sin(2*np.pi*f*2.005*q)+.2*np.sin(2*np.pi*f*3*q)
        add(s,y*e,.034)
        for j in range(12):   # plucked pulse
            q=T(.3);f=N(C[[1,3,4,3][j%4]]+12);add(s+j*.25,np.exp(-q*13)*(np.sin(2*np.pi*f*q)+.3*np.sin(4*np.pi*f*q)),.05)
        for j in range(3):    # heartbeat
            for o,a in((0,.34),(.22,.2)): q=T(.25);add(s+j+o,np.exp(-q*15)*np.sin(2*np.pi*(46*q+3*(1-np.exp(-q*30)))),a)
        q=T(1.6);add(s+1.5,np.exp(-q*3)*np.sin(2*np.pi*1180*q)*np.minimum(1,q/.005),.022)
        s+=3;b+=1
    def noise(dur,cut_):
        y=rng.standard_normal(int(dur*sr));k=int(sr/cut_);return np.convolve(y,np.ones(k)/k,'same')*math.sqrt(k)
    def splash(s,dur,a): y=noise(dur,900);q=np.arange(len(y))/len(y);add(s,y*np.minimum(1,q*8)*(1-q)**1.5,a)
    a,d=st['flip'];splash(a+d*.05,1.6,.10);splash(a+d*.62,2.2,.14)
    a,d=st['air'];splash(a,d*.55,.12)
    a,d=st['hammer']
    for k in range(4):
        for f,g_ in((310,1),(742,.6),(1190,.4),(2130,.2)): q=T(.7);add(a+.5+k*.42,np.exp(-q*9)*np.sin(2*np.pi*f*q),.13*g_)
    a,d=st['dark']
    for k in(.27+.49*.7,.27+.49*.93): q=T(.05);add(a+d*k,np.exp(-q*120)*rng.standard_normal(len(q)),.25)
    a,d=st['hand'];q=T(1.2);add(a+d*.64,np.exp(-q*4)*np.sin(2*np.pi*(60*q+5*(1-np.exp(-q*20)))),.5);splash(a+d*.64,.7,.12)
    for k,(a,d) in st.items():
        if a>0: q=T(.3);add(a-.15,np.sin(np.pi*q/.3)*rng.standard_normal(len(q)),.035)
    return x
if __name__=='__main__': kit.main(scene,SRC,music)
