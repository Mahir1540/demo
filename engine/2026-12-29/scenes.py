# Victor Lustig. run here: python3 scenes.py en out.mp4 [shots.png]
import sys,os; sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import film,math,random,numpy as np
from film import P,W,H,ez,pop
SKIN='#F2C49B';WINE='#8E1F3C';DARK='#2B1420';GOLD='#F4B93E'
L={'src':{'en':'True story · Sources: Smithsonian Magazine, toureiffel.paris','tr':'Gerçek hikâye · Kaynak: Smithsonian Magazine, toureiffel.paris','az':'Real hadisə · Mənbə: Smithsonian Magazine, toureiffel.paris'},
'sold':{'en':'SOLD!','tr':'SATILDI!','az':'SATILDI!'},'own':{'en':'Owner: not him','tr':'Sahibi: o değil','az':'Sahibi: o deyil'},
'rust':{'en':'Tower rusting','tr':'Kule paslanıyor','az':'Qüllə paslanır'},'cost':{'en':'Repairs: very expensive','tr':'Onarım: çok pahalı','az':'Təmir: çox baha'},
'gov':{'en':'OFFICIAL LETTER','tr':'RESMÎ MEKTUP','az':'RƏSMİ MƏKTUB'},'fake':{'en':'FAKE','tr':'SAHTE','az':'SAXTA'},
'ton':{'en':'7,000 tons','tr':'7000 ton','az':'7000 ton'},'sec':{'en':'Top secret','tr':'Çok gizli','az':'Tam məxfi'},
'sale':{'en':'FOR SALE','tr':'SATILIK','az':'SATILIR'},
'pol':{'en':'Call the police?','tr':'Polise gitsem mi?','az':'Polisə gedim?'},'no':{'en':'Too embarrassing…','tr':'Çok utanç verici…','az':'Çox biabırçılıq…'},
'one':{'en':'Paris: 1st try ✓','tr':'Paris: 1. deneme ✓','az':'Paris: 1-ci cəhd ✓'},'two':{'en':'Paris: 2nd try ✕','tr':'Paris: 2. deneme ✕','az':'Paris: 2-ci cəhd ✕'},
'day':{'en':'Day','tr':'Gün','az':'Gün'},'got':{'en':'CAUGHT','tr':'YAKALANDI','az':'TUTULDU'},
'occ':{'en':'Occupation','tr':'Meslek','az':'Peşə'},'app':{'en':'Apprentice salesman','tr':'Çırak satıcı','az':'Şagird satıcı'},'doc':{'en':'Death certificate · 1947','tr':'Ölüm belgesi · 1947','az':'Ölüm sənədi · 1947'}}
film.L.update(L)
def tower(p,x,y,s,f,lit=None):
    """Eiffel tower; x,y = middle of the feet, about 900 tall at s=1"""
    c=p.c;c.save();c.translate(x,y);c.scale(s,s)
    for q in(-1,1):
        c.new_path();c.move_to(q*230,0);c.curve_to(q*150,-190,q*80,-420,q*14,-830);c.line_to(0,-830);c.line_to(0,-470);c.curve_to(q*40,-330,q*60,-250,q*78,-190);c.line_to(q*132,0);c.close_path();p.col(f);c.fill()
    c.new_path();c.move_to(-60,-470);c.line_to(60,-470);c.line_to(14,-830);c.line_to(-14,-830);c.close_path();p.col(f);c.fill()
    p.rr(-172,-200,344,34,6,f);p.rr(-100,-432,200,28,6,f);p.rr(-30,-800,60,16,4,f);p.ln([(0,-820),(0,-900)],f,9)
    c.new_path();c.arc(0,-14,136,math.pi,0);c.set_line_width(20);p.col(f);c.stroke()
    if lit is not None:
        for i in range(8):
            yy=-240-i*66;w=max(10,66-i*7);p.ln([(-w,yy),(w,yy-46)],lit,5);p.ln([(w,yy),(-w,yy-46)],lit,5)
        for q in(-1,1):
            for i in range(3): p.ln([(q*(120-i*4+48*(2-i)/2),-30-i*50),(q*(192-i*32),-70-i*46)],lit,5)
    c.restore()
def eyes(p,mood,t,dx=62,r=36,brow='#3A1E22'):
    bl=(t%2.9)<.12
    for q in(-1,1):
        x=q*dx
        if mood=='happy' or bl: p.arc(x,10,24,math.pi*1.1,math.pi*1.9,'#2A1A22',9)
        else:
            R=r*(1.2 if mood in('shock','worry') else 1);p.ci(x,0,R,'#FFFFFF');o=8*math.sin(t*1.4);p.ci(x+o,5,R*.5,'#2F5D50');p.ci(x+o+6,-2,R*.16,'#FFFFFF')
        d={'sly':14,'worry':-14,'shock':-5,'happy':-4,'calm':0}[mood];p.ln([(x-32*q,-58+d),(x+32*q,-58-d)],brow,11)
def arm(p,a,b,col,glove='#FFFFFF'): p.ln([a,((a[0]+b[0])/2+(30 if b[0]>a[0] else -30),(a[1]+b[1])/2+40),b],col,70);p.ci(b[0],b[1],44,glove)
def count(p,x,y,s,mood,t,hat=True,stripes=False,arms=()):
    c=p.c;c.save();c.translate(x,y+7*math.sin(t*2.3));c.scale(s,s);c.rotate(.035*math.sin(t*1.6))
    body='#D9D4C6' if stripes else WINE
    p.rr(-215,175,430,620 if stripes else 1400,170,body)
    if stripes:
        c.save();c.new_path();c.rectangle(-215,230,430,560);c.clip()
        for i in range(6): p.rr(-215,250+i*92,430,40,0,'#55506A')
        c.restore()
    else:
        p.poly([(-85,170),(85,170),(0,480)],'#FFF7E8');p.poly([(-90,165),(-160,215),(-8,500)],'#6B1230');p.poly([(90,165),(160,215),(8,500)],'#6B1230')
        p.poly([(0,205),(-70,168),(-70,242)],GOLD);p.poly([(0,205),(70,168),(70,242)],GOLD);p.ci(0,205,18,'#C98A1C')
    for a,b in arms: arm(p,a,b,body)
    p.ci(-160,15,32,SKIN);p.ci(160,15,32,SKIN);p.el(0,5,162,195,SKIN)
    c.save();c.new_path();c.save();c.scale(164/197,1);c.arc(0,5,197,0,7);c.restore();c.clip();p.rr(-200,-220,400,105,0,DARK);p.rr(-175,-130,34,90,10,DARK);p.rr(141,-130,34,90,10,DARK);c.restore()
    if hat: p.rr(-125,-400,250,270,26,'#201018');p.rr(-125,-205,250,48,0,GOLD);p.el(0,-150,215,32,'#201018')
    else: p.el(-20,-180,120,38,DARK)
    p.el(-92,62,26,16,'#E8846F',.6);p.el(92,62,26,16,'#E8846F',.6);eyes(p,mood,t)
    if not stripes: p.arc(62,0,52,0,7,GOLD,8);p.ln([(112,20),(140,110),(120,200)],GOLD,4)
    p.el(0,46,17,22,'#DFA27B')
    if mood in('shock','worry'): p.el(0,136,20,24,'#7A2230')
    else: c.new_path();c.arc(8,108,44,.1,math.pi-.1);c.close_path();p.col('#7A2230');c.fill()
    for q in(-1,1):
        c.new_path();c.move_to(0,78);c.curve_to(q*40,64,q*80,120,q*112,76);c.curve_to(q*128,50,q*96,40,q*96,62);c.curve_to(q*96,110,q*40,120,0,96);c.close_path();p.col(DARK);c.fill()
    c.restore()
def dealer(p,x,y,s,mood,t,red=False):
    c=p.c;c.save();c.translate(x,y+6*math.sin(t*2+1));c.scale(s,s);c.rotate(.03*math.sin(t*1.9))
    sk='#F0A58C' if red else '#EDB58F'
    p.rr(-270,160,540,640,200,'#2F6F6B');p.rr(-150,250,300,560,60,'#C98A4B');p.rr(-130,150,40,170,10,'#C98A4B');p.rr(90,150,40,170,10,'#C98A4B')
    p.ci(-205,10,36,sk);p.ci(205,10,36,sk);p.el(0,10,208,185,sk)
    c.save();c.new_path();c.save();c.translate(0,10);c.scale(208,185);c.arc(0,0,1,0,7);c.restore();c.clip();p.el(0,190,230,120,'#B5651D');c.restore()
    p.el(0,-135,205,85,'#4B5563');p.el(60,-88,190,26,'#374151');p.ci(0,-215,16,'#374151')
    p.el(-120,62,36,24,'#E5563F' if red else '#E8846F',.8);p.el(120,62,36,24,'#E5563F' if red else '#E8846F',.8);eyes(p,mood,t,70,38,'#8A4513');p.el(0,52,32,26,'#DB8E70')
    if mood=='happy': c.new_path();c.arc(0,102,44,0,math.pi);c.close_path();p.col('#7A2230');c.fill()
    else: p.arc(0,142,30,math.pi*1.15,math.pi*1.85,'#7A2230',10)
    c.restore()
def roofs(p,y,f,win=None,seed=3):
    r=random.Random(seed);x=-30
    while x<W:
        w=r.randint(120,200);h=r.randint(120,270);p.rr(x,y-h,w+4,h+900,0,f);p.poly([(x-8,y-h),(x+w+12,y-h),(x+w-18,y-h-52),(x+22,y-h-52)],f);p.rr(x+w*.65,y-h-90,24,60,3,f)
        if win:
            for a in range(2):
                for b in range(h//80+1):
                    if r.random()<.6: p.rr(x+26+a*(w*.45),y-h+24+b*76,30,42,6,win)
        x+=w
def cloud(p,x,y,s,f,a=1): [p.el(x+dx*s,y+dy*s,rx*s,ry*s,f,a) for dx,dy,rx,ry in((0,0,110,38),(-40,-28,54,40),(35,-34,62,48))]
def bill(p,x,y,rot,s=1):
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p.rr(-75,-38,150,76,8,'#7FC29B');p.rr(-64,-27,128,54,6,'#CFEBD8');p.ci(0,0,20,'#4B9A6E');c.restore()
def scene(p,id,t,d,l):
    g=lambda k:L[k][l]; k=lambda a:pop((t-a)/.45);c=p.c
    if id=='hook':
        p.bg('#FF8E72','#FFD9A0');p.ci(790,760,150,'#FFF1C9');cloud(p,200+t*9,640,1.1,'#FFFFFF',.7);cloud(p,900-t*7,560,.8,'#FFFFFF',.6)
        tower(p,735,1430,1.0,'#6A3B4A','#A8697A');roofs(p,1470,'#8C4A5E','#FFD98A')
        count(p,330,1110,.95,'sly' if t<d*.5 else 'happy',t,arms=[((180,330),(330,250))])
        def tag(): c.rotate(-.1);p.rr(-190,-70,380,140,20,'#E8283C');p.rr(-176,-56,352,112,14,'#FFFFFF');p.tx(g('sold'),0,0,66,'#E8283C',mw=310)
        p.at(750,1130,k(.7),tag)
        p.at(540,1490,k(d*.6),lambda:(p.rr(-330,-55,660,110,36,'#2B1420'),p.tx(g('own'),0,0,48,GOLD,mw=600)))
    elif id=='paper':
        p.bg('#F7E9CE','#E9C48F');p.rr(80,560,920,560,30,'#5E8C7A');p.rr(110,590,860,500,18,'#BFE3E0');tower(p,800,1090,.52,'#7C6A5B','#A08C7B')
        for i in range(12): p.poly([(60+i*80,520),(140+i*80,520),(140+i*80,600),(100+i*80,628),(60+i*80,600)],'#C6374B' if i%2 else '#FFF7E8')
        count(p,380,960,.85,'calm' if t<d*.4 else 'sly',t)
        p.rr(-20,1500,W+40,460,0,'#8A5A34');p.el(540,1505,560,26,'#A87143')
        def pap():
            c.rotate(-.03);p.rr(-370,-160,740,340,12,'#FFFDF5');p.rr(-340,-136,680,54,6,'#2B1420');p.tx('PARIS 1925',0,-109,38,'#FFFDF5');p.tx(g('rust'),-340,-34,46,'#2B1420',al='l',mw=430);p.tx(g('cost'),-340,30,32,'#C6374B',al='l',mw=430)
            for i in range(3): p.ln([(-335,82+i*30),(60-i*40,82+i*30)],'#CDC4B2',9)
            p.rr(120,-62,220,220,8,'#F3D9A9');tower(p,230,150,.21,'#A4552F')
        p.at(540,1330,k(.25),pap);p.rr(905,1450,110,70,20,'#FFFFFF');p.arc(1015,1482,20,-1.4,1.4,'#FFFFFF',10)
        for i in range(2): p.ln([(940+i*36+8*math.sin(t*2+j*.8+i),1430-j*16) for j in range(5)],'#FFFFFF',7,.6)
    elif id=='letter':
        p.bg('#123A5A','#0B1F38');film.stars(p,t,'#FFE9B0');p.rr(150,760,780,760,10,'#E9D3A4');p.poly([(120,760),(960,760),(880,640),(200,640)],'#54708C')
        for a in range(5):
            for b in range(3): on=(a*3+b*2)%4!=0;p.rr(195+a*146,805+b*165,100,115,46,'#FFCF5C' if on else '#7C8AA0');p.rr(185+a*146,922+b*165,120,12,3,'#C2A36B')
        p.rr(430,1310,220,210,14,'#5E1730');p.ln([(540,1320),(540,1510)],GOLD,6);p.rr(390,1270,300,44,10,WINE);p.tx('HÔTEL',540,1292,30,GOLD);p.rr(-20,1510,W+40,460,0,'#1B2D44')
        def let():
            c.rotate(-.04);p.rr(-360,-210,720,420,16,'#FFFBEF');p.ci(0,-140,38,'#2A4DA0');p.ci(0,-140,26,'#FFFBEF');p.tx('★',0,-141,34,'#2A4DA0');p.tx(g('gov'),0,-62,46,'#1F2A44',mw=640)
            for i in range(3): p.ln([(-290,10+i*44),(290-i*110,10+i*44)],'#C9C2B0',10)
            p.ci(260,130,46,'#C6374B');p.ci(260,130,32,'#E05A6A')
        p.at(540,800,k(.2),let)
        def st(): c.rotate(-.2);p.rr(-190,-62,380,124,16,'#E8283C');p.rr(-178,-50,356,100,12,'#FFFBEF');p.tx(g('fake'),0,0,70,'#E8283C',mw=320)
        p.at(660,930,k(d*.28),st)
        for i in range(4):
            q=(t*.32+i*.25)%1;x=-120+q*1320;y=1180-130*math.sin(q*math.pi)+i*40;c.save();c.translate(x,y);c.rotate(-.15+.1*math.sin(t*4+i));p.rr(-62,-40,124,80,8,'#FFFFFF');p.ln([(-58,-34),(0,10),(58,-34)],'#B9B2A2',6);p.ci(0,14,12,'#C6374B');c.restore()
    elif id=='pitch':
        p.bg('#0F5B4E','#07322F');p.rr(60,520,960,780,24,'#0A463D')
        for i in range(5): p.rr(60+i*216,520,10,780,0,GOLD,.45)
        # easel with tower
        p.ln([(560,1330),(640,620)],'#7A4A24',16);p.ln([(960,1330),(880,620)],'#7A4A24',16);p.rr(530,600,460,640,14,'#FFF7E8');sh=6*math.sin(t*30) if t>d*.5 and t<d*.6 else 0;tower(p,760+sh,1210,.62,'#B4562E','#D98A5F')
        def tag(): c.rotate(.12);p.rr(-200,-52,400,104,16,GOLD);p.ci(-172,0,13,'#0A463D');p.tx(g('sale'),12,0,50,'#2B1420',mw=320)
        p.at(770,705,k(.5),tag)
        count(p,290,1000,.82,'sly',t,arms=[((180,300),(350,190))])
        for i,x in enumerate((180,540,900)): p.ci(x,1545+6*math.sin(t*2+i),92,('#4B5563','#7A4A24','#39415C')[i]);p.rr(x-150,1625,300,300,70,('#374151','#5B3417','#2A3048')[i])
        p.at(540,1345,k(d*.42),lambda:(p.rr(-300,-56,600,112,36,'#2B1420'),p.tx(g('ton'),0,0,62,GOLD,mw=540)))
        p.at(280,590,k(d*.72),lambda:(p.rr(-205,-48,410,96,34,'#FFFFFF'),p.tx(g('sec'),0,0,44,'#C6374B',mw=360)))
    elif id=='buyer':
        fl=t>d*.52
        p.bg('#C9B6E8' if not fl else '#5B5F8A','#8A6FC0' if not fl else '#2E3152')
        p.rr(120,600,300,520,150,'#EFE6FF' if not fl else '#7D82B0');p.rr(660,600,300,520,150,'#EFE6FF' if not fl else '#7D82B0')
        if fl:
            r=random.Random(5)
            for i in range(30): x=r.uniform(130,950);y=600+((r.random()*520+t*700)%520);
            for w0 in(120,660):
                for i in range(12): x=w0+30+i*21;y=680+((i*97+t*600)%380);p.ln([(x,y),(x-7,y+34)],'#CFE0FF',5,.7)
        p.rr(-20,1500,W+40,460,0,'#4B2E63')
        if not fl:
            dealer(p,310,1070,.85,'happy',t);count(p,790,1090,.8,'sly',t)
            p.rr(-20,1500,W+40,460,0,'#4B2E63')
            for i in range(9):
                q=(t*.55+i/9)%1;bill(p,330+q*440,1400-190*math.sin(q*math.pi),q*6,.85)
        else:
            u=t-d*.52;dealer(p,540,1110,1.05,'worry',t,True);p.rr(-20,1500,W+40,460,0,'#2A2140')
            film.bubble(p,560,pop(u/.45),g('pol'),'Paris, 1925','#4C7DFF');film.bubble(p,720,pop((u-.9)/.45),g('no'),'Paris, 1925','#E8283C','#FFE1E4')
            p.el(690,1010+((t*90)%70),12,18,'#9FD8FF')
    elif id=='again':
        a=t<d*.5
        if a:
            p.bg('#FFC94D','#F58F3C');tower(p,250,1470,.86,'#8E3F26','#C9683E');tower(p,835,1470,.86,'#8E3F26','#C9683E');roofs(p,1500,'#B3522C','#FFE9A8',8);count(p,540,1080,.95,'happy',t,arms=[((-180,330),(-320,180)),((180,330),(320,180))])
            film.bubble(p,560,k(.3),g('one'),'1925','#2EB872')
        else:
            u=t-d*.5;p.bg('#7FD3F0','#2B8CC4');cloud(p,250-u*20,700,1.2,'#FFFFFF',.9);cloud(p,860-u*14,800,.9,'#FFFFFF',.9)
            tower(p,130-u*18,1330,.32,'#4A6B80');bx=520+u*50;by=1320+10*math.sin(t*2.4)
            c.save();c.translate(bx,by);c.rotate(.02*math.sin(t*2.4));count(p,60,-215,.5,'worry',t)
            for i in range(2): p.rr(-230+i*110,-330,72,200,8,'#C6374B');p.rr(-230+i*110,-330,72,44,8,'#1F2A44');[p.ci(-194+i*110-((u*70+j*46)%180),-370-((u*50+j*46)%180)*.55,24+j*7,'#FFFFFF',.65) for j in range(4)]
            p.rr(-290,-150,520,80,10,'#FFFFFF');[p.ci(-245+i*64,-110,16,'#2B8CC4') for i in range(8)];p.poly([(-380,-75),(400,-75),(310,110),(-310,110)],'#1F2A44');p.rr(-380,-80,780,18,4,'#C6374B');c.restore()
            c.new_path();c.move_to(0,H);c.line_to(0,1400);[c.line_to(x,1400+16*math.sin(x/70+t*3)) for x in range(0,W+20,20)];c.line_to(W,H);c.close_path();p.col('#14598C');c.fill()
            film.bubble(p,560,pop(u/.45),g('two'),'→ USA','#E8283C','#FFE1E4')
    elif id=='jail':
        p.bg('#1D2746','#0C1024');film.stars(p,t);p.ci(170,640,84,'#FFF1C9');p.ci(205,620,74,'#1D2746')
        p.rr(420,540,700,1100,0,'#7C6E7A')
        for a in range(14):
            for b in range(6): p.rr(424+b*122-(a%2)*60,546+a*74,114,66,6,'#8B7C88' if (a+b)%3 else '#93848F')
        for i,y in enumerate((600,880)):
            for x in(500,820): p.rr(x,y,170,200,12,'#1A1420');[p.ln([(x+34+j*34,y+4),(x+34+j*34,y+196)],'#B7BECB',9) for j in range(4) if not(i==0 and x==500 and j in(1,2))]
        done=t>d*.68;ge=ez(t/(d*.62));L0=720;L1=720+640*ez(t/1.0)
        n=int((L1-L0)/64)
        for i in range(n): xx=585+10*math.sin(t*2+i*.5);p.rr(xx-20,L0+i*64,40,60,14,'#FFFFFF' if i%2 else '#DCE6F5');p.ci(xx,L0+i*64+62,17,'#B9C7DE')
        p.rr(-20,1500,W+40,460,0,'#151A30')
        yy=900+ge*300
        count(p,585,yy,.52,'worry' if not done else 'shock',t,hat=False,stripes=True,arms=[((-190,260),(-10,250))])
        p.rr(-20,1500,W+40,460,0,'#151A30')
        if done:
            f=.5+.5*math.sin(t*14);p.ci(90,1440,46,'#FF3B4A',.35+.6*f);p.ci(990,1440,46,'#4C7DFF',.35+.6*(1-f))
        day=min(27,1+int(26*ez((t-d*.42)/(d*.3)))) if t>d*.42 else 1
        def cal(): p.rr(-150,-160,300,320,28,'#FFFFFF');p.rr(-150,-160,300,86,28,'#E8283C');p.rr(-150,-110,300,36,0,'#E8283C');p.tx(g('day'),0,-116,46,'#FFFFFF');p.tx(str(day),0,40,130,'#2B1420')
        p.at(210,980,k(d*.4),cal)
        p.at(540,1430,pop((t-d*.72)/.45),lambda:(p.rr(-300,-58,600,116,34,'#E8283C'),p.tx(g('got'),0,0,60,'#FFFFFF',mw=540)))
    else:
        p.bg('#F48FB1','#7B3FA0');film.stars(p,t,'#FFE9F3')
        u=t-d*.62
        def doc():
            c.rotate(-.02);p.rr(-420,-230,840,460,22,'#FFFBEF');p.rr(-400,-210,800,420,14,'#E3D6B8');p.rr(-394,-204,788,408,12,'#FFFBEF');p.tx(g('doc'),0,-145,38,'#7A6A55',mw=720);p.ln([(-340,-100),(340,-100)],'#D8C9A8',5)
            p.tx('Victor Lustig' if l!='az' else 'Viktor Lustiq',0,-45,50,'#2B1420');p.tx(g('occ')+':',0,38,34,'#7A6A55',False)
            if u>0: q=ez(u/.5);p.rr(-370,78,740*q,100,18,GOLD);p.tx(g('app'),0,128,58,'#2B1420',mw=690,a=q)
        p.at(540,730,k(.25),doc);count(p,540,1300,.66,'calm' if u<0 else 'happy',t)
        r=random.Random(11)
        for i in range(80):
            a=r.uniform(-math.pi,0);v=r.uniform(300,1150);w=max(0,u);x=540+math.cos(a)*v*w;y=1000+math.sin(a)*v*w+520*w*w
            if u>0 and y<H: c.save();c.translate(x,y);c.rotate(w*5+i);p.rr(-11,-7,22,14,3,r.choice(['#FFD60A','#FFFFFF','#2EDC7C','#4CC3FF','#C6374B']));c.restore()
film.scene=scene
def music(n,cuts):
    """Paris waltz: accordion chords + melody, 3/4"""
    sr=48000;x=np.zeros(n);rng=np.random.default_rng(2);b=60/168
    N=lambda m:440*2**((m-69)/12)
    prog=[(45,57,60,64),(45,57,60,64),(50,57,62,65),(50,57,62,65),(52,56,59,64),(52,56,62,64),(45,57,60,64),(45,57,60,64)]
    mel=[(76,2),(72,1),(69,2),(72,1),(74,2),(77,1),(81,3),(80,2),(76,1),(74,2),(71,1),(72,1),(71,1),(72,1),(69,3)]
    def acc(f,s,dur,a):
        i=int(s*sr);m=min(n,i+int(dur*sr))
        if i>=n:return
        q=np.arange(m-i)/sr;e=np.minimum(1,q/.03)*np.minimum(1,np.maximum(0,dur-q)/.06);y=0
        for det in(.997,1.004):
            for h,g in((1,1),(2,.5),(3,.35),(4,.15),(5,.12)): y=y+g*np.sin(2*np.pi*f*det*h*q)
        x[i:m]+=a*e*y
    T=n/sr;bar=0
    while bar*3*b<T:
        ch=prog[bar%8];s=bar*3*b;i=int(s*sr);m=min(n,i+int(.45*sr));q=np.arange(m-i)/sr
        x[i:m]+=.24*np.exp(-q*7)*(np.sin(2*np.pi*N(ch[0])*q)+.3*np.sin(4*np.pi*N(ch[0])*q))
        for j in(1,2):
            for c in ch[1:]: acc(N(c),s+j*b,b*.5,.016)
            i=int((s+j*b)*sr);m=min(n,i+int(.06*sr))
            if i<n: q=np.arange(m-i)/sr;x[i:m]+=.025*np.exp(-q*60)*rng.standard_normal(m-i)
        bar+=1
    s=0;j=0
    while s<T:
        m_,l_=mel[j%len(mel)];acc(N(m_-(12 if (j//len(mel))%2 else 0)),s,l_*b*.95,.03);s+=l_*b;j+=1
    for c in cuts:
        s=int(max(0,c-.2)*sr);m=min(n,s+int(.4*sr));q=np.arange(m-s)/sr;x[s:m]+=.05*np.sin(np.pi*q/.4)*rng.standard_normal(m-s)
    return x
film.music=music
if __name__=='__main__': film.build(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None)
