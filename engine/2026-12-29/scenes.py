# Vesna Vulovic, JAT 367. run here: python3 scenes.py en out.mp4 | python3 scenes.py en - sheet.png
import sys,os; sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import kit,film,math,random,numpy as np,cairo
from kit import cut,zoom
from film import W,H,ez,pop,rgb
SK='#F6C9A6';SKD='#E3A67F';HR='#A8432B';HRD='#7E2C1D';UN='#0FA3A3';UND='#0A7C80';RE='#FF5A5F';YE='#FFC933';IN='#26304F'
SRC={'en':'True story · Sources: Guinness World Records, AP/CBS, RFE/RL','tr':'Gerçek hikâye · Kaynak: Guinness World Records, AP/CBS, RFE/RL','az':'Real hadisə · Mənbə: Guinness World Records, AP/CBS, RFE/RL'}
L={'sup':{'en':'Not her flight?','tr':'Onun uçuşu değil mi?','az':'Onun uçuşu deyil?'},'crew':{'en':'CREW','tr':'EKİP','az':'HEYƏT'},
'ang':{'en':'At an angle','tr':'Eğik iniş','az':'Maili eniş'},'aaa':{'en':'AAAH!','tr':'AAAH!','az':'AAAH!'},'alive':{'en':'ALIVE!','tr':'YAŞIYOR!','az':'SAĞDIR!'},
'lost':{'en':'27 lives lost','tr':'27 kişi öldü','az':'27 nəfər həlak oldu'},'mo':{'en':'MONTH','tr':'AY','az':'AY'},'mem':{'en':'The fall?','tr':'Düşüş mü?','az':'Düşmə?'},
'rec':{'en':'Guinness record','tr':'Guinness rekoru','az':'Guinness rekordu'},'day':{'en':'Days in a coma','tr':'Günlerce koma','az':'Günlərlə koma'}}
R=random.Random
def num(n,l): return f'{n:,}'.replace(',',{'en':',','tr':'.','az':' '}[l])
def glow(p,x,y,r,f,a=.5):
    g=cairo.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*rgb(f),a);g.add_color_stop_rgba(1,*rgb(f),0);p.c.set_source(g);p.c.new_path();p.c.arc(x,y,r,0,7);p.c.fill()
def label(p,x,y,k,txt,f='#FFFFFF',tc=IN,z=54,mw=760):
    p.font(z);w=min(mw,p.c.text_extents(txt).x_advance);p.at(x,y,k,lambda:(p.rr(-w/2-36,-54,w+72,108,34,f),p.tx(txt,0,0,z,tc,mw=mw)))
def cloud(p,x,y,s,f='#FFFFFF',a=1):
    c=p.c;c.save();c.translate(x,y);c.scale(s,s);c.push_group()
    p.rr(-190,-30,380,80,40,f);p.ci(-90,-40,75,f);p.ci(20,-80,100,f);p.ci(115,-30,65,f)
    c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def clouds(p,t,sp,n=7,seed=2,a=.9,f='#FFFFFF',s=1):
    r=R(seed)
    for i in range(n):
        z=.6+r.random()*.9;x=r.uniform(-50,1130);y=2200-((t*sp*z+r.random()*2600)%2600);cloud(p,x,y,z*s,f,a)
def streaks(p,t,n=22,f='#FFFFFF',a=.55,sp=2600,rot=0):
    r=R(9);c=p.c;c.save();c.translate(540,960);c.rotate(rot);c.translate(-540,-960)
    for i in range(n): x=r.uniform(-200,1280);y=2400-((t*sp*(.7+.6*r.random())+r.random()*2800)%2800);p.ln([(x,y),(x,y+r.uniform(90,220))],f,7,a)
    c.restore()
def mount(p,y,f='#8FA6D6',sn='#F7FAFF',seed=1,h=260,n=5):
    r=R(seed);w=1300/n
    for i in range(n+1):
        x=-100+i*w+r.uniform(-30,30);hh=h*(.65+.5*r.random());p.poly([(x-w*.85,y),(x,y-hh),(x+w*.85,y)],f)
        q=.36;p.poly([(x-w*.85*q,y-hh*(1-q)),(x,y-hh),(x+w*.85*q,y-hh*(1-q)),(x+w*.12,y-hh*(1-q*.72)),(x,y-hh*(1-q*1.15)),(x-w*.14,y-hh*(1-q*.75))],sn)
def pine(p,x,y,s,f='#1F6B57',sn=True,rot=0):
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);p.rr(-16,-40,32,60,4,'#6B4630')
    for j in range(3):
        w=130-j*30;yy=-30-j*95;p.poly([(-w,yy),(w,yy),(0,yy-160)],f)
        if sn: p.poly([(-w*.42,yy-93),(0,yy-160),(w*.42,yy-93),(w*.16,yy-78),(0,yy-96),(-w*.18,yy-76)],'#F4F8FF')
    c.restore()
def flakes(p,t,n=45,sp=150,a=.9):
    r=R(12)
    for i in range(n): p.ci((r.random()*1200+30*math.sin(t*1.3+i))%1120-20,(r.random()*1950+t*sp*(.6+r.random()))%1950,r.uniform(4,11),'#FFFFFF',a)
def face(p,mood,t,look=None):
    bl=(t%2.9)<.11 and mood not in('sleep','scream','shock')
    for q in(-1,1):
        x=q*64
        if mood=='sleep': p.arc(x,4,28,math.pi*.12,math.pi*.88,'#4A2018',9)
        elif mood=='happy' or bl: p.arc(x,12,28,math.pi*1.1,math.pi*1.9,'#4A2018',10)
        elif mood=='scream':
            p.ln([(x-30*q,-20),(x+18*-q*-1*-1,0),(x-30*q,22)] if False else [(x+30*q,-24),(x-26*q,2),(x+30*q,26)],'#4A2018',11)
        else:
            r=48 if mood in('shock','worry') else 41;p.ci(x,0,r,'#FFFFFF');o=look if look is not None else 9*math.sin(t*1.4);p.ci(x+o,4,r*.56,'#2D7F5E');p.ci(x+o,4,r*.32,'#17231F');p.ci(x+o+8,-6,r*.17,'#FFFFFF')
            if mood not in('shock','worry'): p.ln([(x+q*38,-22),(x+q*58,-36)],'#4A2018',8)
        d={'worry':-15,'shock':-12,'scream':12,'happy':-4,'calm':0,'sleep':0}[mood];p.ln([(x-30*q,-70+d),(x+30*q,-70-d)],HRD,10)
    p.ln([(-6,46),(6,48)],SKD,12)
    if mood=='shock': p.el(0,104,28,34,'#7A1F2B');p.el(0,120,16,13,'#F07A82')
    elif mood=='scream': p.el(0,108,44,48,'#7A1F2B');p.el(0,134,28,18,'#F07A82');p.rr(-28,66,56,14,6,'#FFFFFF')
    elif mood=='worry': p.arc(0,126,30,math.pi*1.15,math.pi*1.85,'#7A1F2B',10)
    elif mood=='happy': c=p.c;c.new_path();c.arc(0,80,48,0,math.pi);c.close_path();p.col('#7A1F2B');c.fill();p.rr(-34,80,68,14,5,'#FFFFFF')
    else: p.arc(0,80,26,.5,math.pi-.5,'#7A1F2B',9)
def vesna(p,x,y,s,mood,t,arms=(),wind=0,hat=True,out='uni',rot=0,look=None,hair=HR,shake=0,bandage=False,body=True,bob=5):
    """x,y = middle of the face; wind>0 blows the hair up; generic cartoon flight attendant"""
    c=p.c;hd=HRD if hair==HR else '#2B2438';c.save();c.translate(x+shake*math.sin(t*50),y+bob*math.sin(t*2.3));c.rotate(rot+.03*math.sin(t*1.6));c.scale(s,s)
    if wind:
        for j in range(9):
            a=-170+j*42;p.poly([(a-34,-60),(a+34,-60),(a*1.25+26*math.sin(t*16+j),-330-50*wind*(1+math.sin(j*2.3)*.4)+20*math.sin(t*21+j*2))],hd if j%2 else hair)
        p.rr(-196,-170,392,250,120,hd)
    else: p.rr(-206,-190,412,420,150,hd)
    if body:
        p.rr(-52,140,104,130,36,SKD);top={'uni':UN,'gown':'#CFE6F5','coat':'#E9A23B'}[out];p.rr(-215,222,430,560,130,top)
        if out=='uni':
            p.poly([(-90,222),(90,222),(0,400)],'#FFFFFF');p.poly([(-56,214),(56,214),(0,290)],SKD);p.poly([(-96,216),(-20,330),(-150,330)],UND);p.poly([(96,216),(20,330),(150,330)],UND)
            p.poly([(-74,262),(74,262),(30,318),(-30,318)],RE);p.poly([(0,300),(70,390),(20,400)],RE)
            for j in range(3): p.ci(0,450+j*80,15,YE)
        elif out=='gown':
            for j in range(10): p.ci(-150+(j%5)*75,330+(j//5)*120,10,'#8DB9D9')
        else: p.rr(-60,206,120,70,30,RE);p.rr(20,240,60,220,20,RE)
    for a,b in arms: p.ln([a,((a[0]+b[0])/2+(24 if b[0]>a[0] else -24),(a[1]+b[1])/2+20),b],{'uni':UN,'gown':'#CFE6F5','coat':'#E9A23B'}[out],62);p.ci(b[0],b[1],42,SK)
    p.ci(-166,20,28,SK);p.ci(166,20,28,SK);p.ci(-170,52,12,YE);p.ci(170,52,12,YE);p.rr(-168,-170,336,362,160,SK)
    c.save();c.new_path();c.rectangle(-230,-260,460,190);c.clip();p.rr(-182,-196,364,380,170,hair);c.restore()
    p.el(70,-88,110,42,hair);p.el(-90,-92,84,36,hair)
    p.el(-112,62,28,17,'#FF8E7E',.55);p.el(112,62,28,17,'#FF8E7E',.55);face(p,mood,t,look)
    if bandage: p.rr(-176,-160,352,84,30,'#FFFFFF');[p.ln([(-150+j*75,-156),(-120+j*75,-82)],'#D6E0EA',6) for j in range(5)];p.rr(52,-140,26,44,4,RE);p.rr(43,-131,44,26,4,RE)
    elif hat: p.rr(-120,-262,240,92,34,UND);p.rr(-130,-196,260,34,14,UN);p.ci(0,-214,22,YE)
    c.restore()
TAIL=UN
def plane(p,x,y,s,rot=0,part='all',t=0):
    """side view, nose right"""
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    def jag(x0,d): return [(x0,-80),(x0+d*30,-45),(x0-d*8,-12),(x0+d*34,20),(x0,50),(x0+d*20,80)]
    c.save()
    if part=='front': c.new_path();[c.line_to(*q) for q in jag(20,-1)+[(900,400),(900,-400)]];c.clip()
    if part=='tail': c.new_path();[c.line_to(*q) for q in jag(-20,1)+[(-900,400),(-900,-400)]];c.clip()
    p.poly([(-430,-60),(-560,-290),(-450,-290),(-290,-60)],TAIL);p.poly([(-590,-310),(-400,-310),(-430,-270),(-560,-270)],'#E8EEF6')
    p.rr(-400,-70,190,70,34,'#C6D0E0')
    p.rr(-480,-80,980,160,80,'#FFFFFF');p.poly([(-520,-70),(-300,-80),(-300,80),(-360,70)],'#FFFFFF');p.rr(-430,8,930,26,8,RE)
    p.poly([(500,-30),(440,-66),(400,-66),(400,-26),(505,-26)],IN)
    for j in range(13): p.rr(-290+j*50,-46,28,38,10,'#5CC3E8')
    p.rr(-380,-60,200,76,36,'#AEBBD0');p.ci(-196,-22,32,IN)
    p.poly([(100,40),(-60,40),(-230,150),(-150,150)],'#C6D0E0');c.restore()
    if part!='all':
        for q in jag(20 if part=='front' else -20,-1 if part=='front' else 1): p.ci(q[0],q[1],12,'#4A4F63')
    c.restore()
def cart(p,x,y,s,rot=0):
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    p.rr(-130,-190,260,400,24,'#D3DCE8');p.rr(-146,-212,292,46,18,'#8D9BB3')
    for j in range(3): p.rr(-108,-146+j*110,216,92,12,'#F5F8FC');p.rr(-40,-112+j*110,80,16,8,'#8D9BB3')
    for q in(-1,1): p.ci(q*90,232,28,IN);p.ci(q*90,232,11,'#D3DCE8')
    p.rr(-100,-262,50,56,8,RE);p.rr(-30,-250,60,44,8,'#FFFFFF');p.rr(50,-276,40,70,10,'#3FA66B');c.restore()
def piece(p,x,y,s,rot,mood,t,wind=1,shake=0):
    """broken fuselage section, cut open toward us, with her and the cart inside"""
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    jl=[(-440,-300),(-390,-200),(-470,-110),(-400,0),(-480,120),(-410,220),(-450,300)];jr=[(440,300),(390,190),(480,90),(400,-20),(470,-130),(400,-220),(450,-300)]
    p.poly([(a*1.03,b*1.13) for a,b in jl+jr],'#FFFFFF')
    p.poly([(a*.985,b*.93) for a,b in jl+jr],'#F3D9A8')
    c.save();c.new_path();[c.line_to(a*.985,b*.93) for a,b in jl+jr];c.close_path();c.clip()
    for j in range(4): p.rr(-370+j*210,-210,110,140,46,'#FFFFFF');p.rr(-356+j*210,-196,82,112,36,'#6CC9EC')
    p.rr(-600,190,1200,120,0,'#8D6E9F')
    p.rr(-390,-10,120,230,40,'#5B6BB5');p.rr(-400,120,190,80,30,'#7484CF')
    vesna(p,-40,-40,.66,mood,t,wind=wind*.5,shake=shake,arms=[((-190,330),(-330,120+30*math.sin(t*9)))]);cart(p,215,75,.86,-.10)
    p.ln([(130,130),(90,140)],UN,40);c.restore()
    p.ln([(-452,-318),(-20,-338),(452,-318)],'#DCE5F0',26);p.ln([(-455,318),(455,318)],RE,30)
    for a,b in((-470,-110),(480,90),(-480,120),(470,-130)): p.ln([(a,b),(a*1.13,b-24+16*math.sin(t*20+b))],'#7A849B',9)
    c.restore()
def small(p,x,y,s,rot,t): 
    piece(p,x,y,s,rot,'shock',t)
def sky(p,a='#2E8BE6',b='#BDE6FB'): p.bg(a,b)
def villager(p,x,y,s,mood,t,arm=None,lantern=False,look=0):
    c=p.c;c.save();c.translate(x,y+5*math.sin(t*2));c.scale(s,s);S='#EDB48C'
    p.rr(-250,190,500,640,140,'#5E4634');p.rr(-30,200,60,620,10,'#4A3527');[p.ci(60,330+j*110,16,'#D9B26A') for j in range(4)];p.rr(-150,170,300,96,44,'#C8453C')
    if arm:
        a,b=arm;p.ln([a,((a[0]+b[0])/2,(a[1]+b[1])/2+30),b],'#5E4634',76);p.ci(b[0],b[1],48,'#3E6E4F')
        if lantern: glow(p,b[0],b[1]+130,330,'#FFD873',.6);p.arc(b[0],b[1]+60,40,math.pi,0,'#2B2B33',9);p.rr(b[0]-52,b[1]+58,104,150,20,'#2B2B33');p.rr(b[0]-36,b[1]+78,72,106,12,'#FFE79A');p.el(b[0],b[1]+140,14,30,'#FF9B3D')
    p.ci(-170,20,34,S);p.ci(170,20,34,S);p.rr(-170,-170,340,370,150,S);p.el(0,150,150,80,'#C9CED8');p.rr(-170,40,40,120,20,'#C9CED8');p.rr(130,40,40,120,20,'#C9CED8')
    for q in(-1,1):
        r=48 if mood=='shock' else 38;p.ci(q*62,0,r,'#FFFFFF');p.ci(q*62+look,4,r*.5,'#3E4C7A');p.ci(q*62+look+6,-4,r*.16,'#FFFFFF');d=-14 if mood=='shock' else 0;p.ln([(q*62-32,-62+d),(q*62+32,-62+d)],'#C9CED8',16)
    p.el(0,54,32,26,'#DB9670');p.el(-46,98,62,26,'#E4E8EF');p.el(46,98,62,26,'#E4E8EF')
    if mood=='shock': p.el(0,148,24,24,'#5A1F22')
    else: p.arc(0,130,26,.4,math.pi-.4,'#5A1F22',8)
    p.rr(-205,-215,410,130,60,'#4B3324');p.rr(-150,-310,300,170,80,'#6E4C35');p.rr(-240,-160,80,190,38,'#4B3324');p.rr(160,-160,80,190,38,'#4B3324');c.restore()
def forest(p,t,a,b,tree,ground,y=1330,seed=4,sn=True):
    p.bg(a,b);r=R(seed)
    for i in range(9): pine(p,-20+i*140,y-60+r.uniform(-20,20),.95+.4*r.random(),tree[0],sn)
    for i in range(7): pine(p,30+i*180,y+30,1.15+.35*r.random(),tree[1],sn)
    p.el(300,y+90,800,130,ground);p.el(900,y+110,700,130,ground);p.rr(-20,y+90,W+40,900,0,ground)
def altim(p,x,y,s,q,l):
    """round altimeter, q=0 top .. 1 ground"""
    def d():
        p.ci(0,0,330,IN);p.ci(0,0,290,'#FFFFFF')
        for j in range(20): a=j*math.pi/10;p.ln([(math.cos(a)*(225 if j%2==0 else 245),math.sin(a)*(225 if j%2==0 else 245)),(math.cos(a)*270,math.sin(a)*270)],IN,10 if j%2==0 else 6)
        a=-math.pi/2-q*math.pi*2*3;p.ln([(-40*math.cos(a),-40*math.sin(a)),(210*math.cos(a),210*math.sin(a))],RE,22);p.ci(0,0,30,IN);p.rr(-165,55,330,104,20,IN);p.tx(num(int(round(10160*(1-q),-1)),l)+' m',0,107,62,YE,mw=300)
    p.at(x,y,s,d)
def scene(p,id,t,d,l):
    g=lambda k:L[k][l];c=p.c
    if id=='hook':
        i,u,n=cut(t,d,(.42,.70));q=u/n
        if i==0:
            sky(p,'#1C6FD6','#A7DDF8');mount(p,1960,h=200);clouds(p,t+3,1500,8);streaks(p,t)
            zoom(c,q,1,1.12,540,930);piece(p,520,960+14*math.sin(t*7),.98,-.16+.08*math.sin(t*3),'scream',t)
            p.ln([(1010,520),(1010,1350)],'#FFFFFF',10);y=540+780*q;p.poly([(1010,y),(960,y-34),(960,y+34)],RE)
        elif i==1:
            sky(p,'#FF6B57','#FFC27A');streaks(p,t,16,a=.35)
            def d_():
                p.el(0,-120,300,230,'#FFFFFF');p.rr(-320,-120,640,260,0,'#FF8B63')
                for j in range(4): p.el(-225+j*150,-116,75,38,'#FF8B63')
                p.ln([(-70,-340),(-110,-130)],RE,10);p.ln([(70,-340),(110,-130)],RE,10)
                for z in(-290,-100,100,290): p.ln([(z,-120),(0,210)],'#FFFFFF',9)
                p.rr(-60,190,120,140,26,IN);p.arc(0,0,390,0,7,RE,44);p.ln([(-274,-274),(274,274)],RE,44)
            p.rr(120,600,840,740,0,'#FF8B63',0);p.at(540,950,pop(.4+u/.3),d_)
        else:
            zoom(c,q,1,1.12,540,930);sky(p,'#1C6FD6','#A7DDF8');streaks(p,t,28);vesna(p,540,960,1.5,'shock',t,wind=1.3,hat=False,shake=4,look=0)
    elif id=='mix':
        i,u,n=cut(t,d,(.34,.66));q=u/n
        if i==0:
            p.bg('#FFD9C2','#FFF1DC');p.rr(60,560,960,520,40,'#8FD3F0');p.ci(850,680,70,YE);cloud(p,300,720,.7);plane(p,560+60*q,900,.62);p.rr(60,1010,960,70,0,'#9AA7B8');p.ln([(540,560),(540,1080)],'#FFF6E8',22);p.rr(-20,1330,W+40,700,0,'#E79C7E')
            vesna(p,540,1130,.92,'worry',t,look=18*math.sin(t*3));label(p,540,650,pop((u-.35)/.3),g('sup'),z=52)
        elif i==1:
            p.bg('#273A7A','#111A3D');p.rr(110,560,860,760,40,'#0B1129');p.rr(140,590,800,120,20,YE);p.tx(g('crew'),540,650,70,IN)
            for j in range(3):
                y=790+j*180;p.rr(150,y-70,780,140,20,'#1B2650')
                if j==1: p.tx('VESNA ?',540,y,84,YE if int(u*6)%2 else RE)
                else: [p.rr(230+m*110,y-18,90,36,18,'#4A5C9A') for m in range(6)]
        else:
            p.bg('#7A4FD0','#C79BF2');p.poly([(540,-20),(1100,-20),(1100,1940),(540,1940)],'#FF8E72')
            vesna(p,285,940,.86,'worry',t,look=20);vesna(p,795,940,.86,'calm',t+1,look=-20,hair='#4A3F63')
            for x in(285,795): p.at(x,1230,pop((u-.15)/.3),lambda:(p.rr(-165,-50,330,100,18,'#FFFFFF'),p.tx('VESNA',0,0,62,IN)))
            p.at(540,700,pop((u-.45)/.3),lambda:(p.ci(0,0,85,YE),p.tx('?',0,0,120,IN)))
    elif id=='boom':
        i,u,n=cut(t,d,(.36,.5));q=u/n
        if i==0:
            sky(p,'#2456B8','#FFD6A8');p.ci(860,600,90,'#FFF2C4');mount(p,1560,'#7C93CC',h=380);p.rr(-20,1558,W+40,500,0,'#E9F0FF')
            for j in range(4): cloud(p,1200-(t*260+j*380)%1500,1240+60*(j%2),.8,a=.95)
            plane(p,300+260*q,900-20*q,.82,-.03);label(p,320,620,pop((u-.4)/.3),num(10160,l)+' m',YE,z=62)
        elif i==1:
            s=14*math.sin(t*70);c.translate(s,s*.6);p.bg('#FFF0B8','#FF8A3C');K=ez(u/.35)
            for r_,f in((620,RE),(470,'#FF9B2E'),(330,YE),(180,'#FFFFFF')):
                p.poly([(540+math.cos(j*math.pi/14)*r_*K*(1.3 if j%2 else .85),950+math.sin(j*math.pi/14)*r_*K*(1.3 if j%2 else .85)) for j in range(28)],f)
        else:
            sky(p,'#33427F','#F5A97A');mount(p,1960,'#7C93CC',h=300);clouds(p,t,900,5,a=.55);e=ez(q)
            for (x0,y0,x1,y1) in((620,900,860,1250),(430,900,250,1130)):
                for j in range(9): v=j/9;p.ci(x0+(x1-x0)*e*v,y0-140+(y1-y0+140)*e*v,24+34*(1-v),'#4A4560',.35)
            plane(p,560+250*e,900+330*e,.74,.25+.5*q,'front');plane(p,520-190*e,900+210*e,.74,-.15-.5*q,'tail')
            r=R(3)
            for j in range(18): a=r.uniform(0,6.3);v=r.uniform(150,620)*e;c.save();c.translate(540+v*math.cos(a),900+v*math.sin(a)*.7+260*q*q);c.rotate(t*5+j);p.rr(-18,-11,36,22,4,r.choice(['#FFFFFF','#C6D0E0',RE]));c.restore()
    elif id=='cart':
        i,u,n=cut(t,d,(.24,.56));q=u/n
        def cabin(k):
            c.translate(540,960);c.rotate(k);c.scale(1.35,1.35);c.translate(-540,-960);p.bg('#F3D9A8','#E2B77C')
            for j in range(-2,8): p.rr(j*230-40,700,130,180,52,'#FFFFFF');p.rr(j*230-24,716,98,148,42,'#6CC9EC')
            p.rr(-600,560,2400,60,20,'#D19B62');p.rr(-600,1330,2400,1200,0,'#8D6E9F')
        if i==0:
            c.save();cabin(.12+.12*q);[p.rr(90+j*760,1010,150,330,50,'#5B6BB5') for j in range(2)];cart(p,250+430*q*q,1140,1.0,.05*math.sin(t*20));c.restore()
            r=R(5)
            for j in range(9): x=(r.random()*1200+u*900)%1200-60;y=620+r.random()*600;c.save();c.translate(x,y);c.rotate(t*6+j);p.rr(-26,-32,52,64,10,['#FFFFFF',RE,'#3FA66B'][j%3]);c.restore()
        elif i==1:
            c.save();cabin(-.1);vesna(p,430,980,.95,'scream' if q<.5 else 'worry',t,shake=5,wind=.4,arms=[((-190,330),(-300,60)),]);x=1150-430*ez(u/.35);cart(p,x,1190,1.15,-.12);c.restore()
            if .2<u<.7:
                for j in range(8): a=j*math.pi/4+.3;p.ln([(600+130*math.cos(a),1130+130*math.sin(a)),(600+230*math.cos(a),1130+230*math.sin(a))],YE,18)
        else:
            sky(p,'#33427F','#F5A97A');clouds(p,t,1300,6,a=.5);streaks(p,t);zoom(c,q,.9,1.02,540,960);piece(p,540,960,1.0,.13*math.sin(t*2.4),'worry',t)
    elif id=='fall':
        i,u,n=cut(t,d,(.36,.66));q=u/n
        if i==0:
            Q=.05+.35*q;sky(p,'#3A57A8','#F2B79A');clouds(p,t,2300,9);streaks(p,t,26);piece(p,400,1010,.62,-.3+.5*q,'scream',t);altim(p,800,760,.62,Q,l)
        elif i==1:
            p.bg('#E4ECFA','#B9CBE8');clouds(p,t,2600,16,a=.9,s=1.5);small(p,400,1120,.55,.2+.4*q,t);clouds(p,t+1,3000,4,seed=8,a=.75,s=1.7);altim(p,800,760,.62,.4+.3*q,l)
        else:
            p.bg('#5E6FA8','#C9D6F2');zoom(c,q*q,1,1.7,540,1050);r=R(6);p.el(540,1500,1100,700,'#F2F6FF')
            for j in range(60): a=r.uniform(0,6.3);v=r.uniform(60,900);x=540+v*math.cos(a);y=1250+v*math.sin(a)*.62;p.at(x,y,.35+(y-700)/1900,lambda:(p.ci(0,0,70,'#1F6B57'),p.ci(-6,-6,46,'#2F8A6E'),p.ci(-10,-10,22,'#F4F8FF'))) if y>830 else None
            c.identity_matrix();small(p,540,900,.52-.2*q,.6+.5*q,t);streaks(p,t,18,a=.7)
    elif id=='snow':
        i,u,n=cut(t,d,(.38,.62));q=u/n
        def slope(): 
            p.bg('#4E5C9A','#E8B4A6');flakes(p,t,30);mount(p,1500,'#8595CC',h=420,seed=5);p.poly([(-20,960),(1100,1520),(1100,1940),(-20,1940)],'#F4F8FF')
            for j in range(7): x=60+j*160;pine(p,x,960+(x+20)*.5+20,1.0+.25*math.sin(j*3))
        if i==0:
            slope();k=ez(q) if q>.99 else q;p.ln([(-60,560),(900,1230)],'#FFFFFF',9,.6);piece(p,40+560*q,610+430*q,.42,.52,'scream',t);label(p,730,640,pop((u-.2)/.3),g('ang'),YE,z=54)
        elif i==1:
            s=16*math.sin(t*66)*(1-q);c.translate(s,s);slope();K=ez(u/.5)
            r=R(4)
            for j in range(5): x=250+j*130;pine(p,x,1290+j*40,1.0,rot=(.5+.9*K)*(1 if j>1 else .7))
            piece(p,620+120*K,1080+90*K,.45,.5,'scream',t)
            for j in range(34): a=r.uniform(-3.0,-.1);v=r.uniform(120,760);p.ci(640+v*K*math.cos(a),1330+v*K*math.sin(a)+500*u*u,r.uniform(22,75)*(1-.4*K),'#FFFFFF',.95)
        else:
            forest(p,t,'#5B5F9E','#F0B8A2',('#3F7F78','#1F6B57'),'#F4F8FF',1240);zoom(c,q,1,1.05);pine(p,190,1390,1.0,rot=-1.0)
            piece(p,560,1200,.72,.12,'sleep',0 if False else t*.3,wind=0);p.el(260,1440,360,90,'#FFFFFF');p.el(830,1450,380,100,'#FFFFFF');p.rr(-20,1450,W+40,600,0,'#FFFFFF');flakes(p,t,60)
            for j in range(4): v=(t*.35+j*.25)%1;p.ci(850+70*v,950-330*v,30+50*v,'#4A4560',.28*(1-v))
    elif id=='scream':
        i,u,n=cut(t,d,(.4,.68));q=u/n
        if i==0:
            forest(p,t,'#0E1638','#27336B',('#16284F','#101E3E'),'#5C6BA8',1260,sn=False);film.stars(p,t);p.ci(850,620,60,'#F4EBC2');flakes(p,t,35,a=.6)
            if u>.5: 
                for j in range(3): v=((u-.5)*1.4+j*.33)%1;p.arc(1120,900,120+480*v,math.pi*.78,math.pi*1.22,YE,14)
                label(p,860,900,pop((u-.55)/.25),g('aaa'),YE,z=76)
            villager(p,390,1050,.86,'calm' if u<.6 else 'shock',t,arm=((-200,330),(-250,470)),lantern=True,look=0 if u<.6 else 20)
        elif i==1:
            p.bg('#8E2436','#3B0C1E');glow(p,540,950,560,'#FFD873',.25)
            def bag(): p.arc(0,-190,110,math.pi,0,'#4B3324',34);p.rr(-330,-190,660,480,70,'#F5EEDD');p.rr(-330,-30,660,30,0,'#D9CBB0');p.ci(0,50,150,'#FFFFFF');p.rr(-34,-60,68,220,12,RE);p.rr(-110,16,220,68,12,RE)
            c.save();c.translate(540,960);c.rotate(.05*math.sin(t*4));c.translate(-540,-960);p.at(540,960,pop(u/.3),bag);c.restore()
        else:
            forest(p,t,'#0E1638','#27336B',('#16284F','#101E3E'),'#7A88C4',1200,sn=False);glow(p,330,1000,620,'#FFD873',.55);zoom(c,q,1,1.05)
            piece(p,700,1130,.72,.06,'worry',t,wind=0);villager(p,220,1010,.66,'shock',t,arm=((200,330),(330,170)),lantern=True,look=20);p.el(300,1510,700,110,'#A9B4E0');p.el(900,1520,500,100,'#A9B4E0');flakes(p,t,35,a=.7);label(p,640,610,pop((u-.25)/.3),g('alive'),YE,z=84)
    elif id=='bed':
        i,u,n=cut(t,d,(.36,.65));q=u/n
        if i==0:
            p.bg('#10314A','#071824');p.rr(190,520,700,880,40,'#0B2233');p.rr(215,545,650,830,30,'#12425E');B='#CDEFFF'
            p.rr(450,590,180,190,86,B);p.rr(490,730,100,80,24,B);p.ci(505,690,24,'#12425E');p.ci(575,690,24,'#12425E')
            for j in range(7): p.rr(518,825+j*38,44,28,8,B)
            for j in range(4): p.arc(540,930+j*46-60,150-j*8,.25,math.pi*.4,B,12);p.arc(540,930+j*46-60,150-j*8,math.pi*.6,math.pi-.25,B,12)
            p.el(540,1110,120,44,B);[p.ln([(540+q_*70,1130),(540+q_*85,1330)],B,34) for q_ in(-1,1)]
            for a,(x,y) in zip((.25,.95,1.55,1.75),((585,640),(540,940),(460,1235),(620,1235))):
                if u>a: k=pop((u-a)/.3);p.at(x,y,k,lambda:(p.arc(0,0,66,0,7,RE,13),p.ln([(-30,-20),(-6,4),(6,-10),(32,18)],RE,10)))
        elif i==1:
            nt=int(u*2.4)%2;p.bg('#24305E' if nt else '#BFE8E4','#3E4C86' if nt else '#E8F7F1');p.rr(680,560,300,330,24,'#FFFFFF');p.rr(700,580,260,290,14,'#0E1638' if nt else '#7CCBEA');p.ci(830,720,56,'#F4EBC2' if nt else YE)
            p.rr(90,640,340,240,26,IN);pts=[(110+m*15,770-(80 if m%7==3 else -30 if m%7==4 else 0)) for m in range(21)];k=int(1+(u*14)%20);p.ln(pts[:k+1],'#4CE0A0',10)
            p.rr(60,1000,50,480,16,'#8D9BB3');p.rr(110,1090,330,150,60,'#FFFFFF')
            c.save();c.translate(340,1080);c.rotate(-.25);vesna(p,0,0,.72,'sleep',t,hat=False,out='gown',bandage=True,body=False,bob=2);c.restore()
            p.rr(300,1200,760,240,60,'#6FA8DC');p.rr(300,1200,150,240,50,'#FFFFFF');p.rr(60,1420,1000,50,14,'#8D9BB3')
            label(p,540,990 if False else 950,0,g('day'))
        else:
            p.bg('#1D2350','#6C5A94');film.stars(p,t);mount(p,1130,'#4C5690','#C9D2F2',seed=5,h=330);p.rr(-20,1125,W+40,900,0,'#C9D2F2')
            for j in range(27): x=120+(j%9)*105;y=1190+(j//9)*85;glow(p,x,y-20,60,'#FFC25E',.6);p.rr(x-16,y-22,32,42,8,'#FFE9B0');p.el(x,y-34,7,14,'#FF8A3C')
            label(p,540,680,pop((u-.2)/.35),g('lost'),'#0E1638','#FFFFFF',z=56)
    elif id=='walk':
        i,u,n=cut(t,d,(.36,.62));q=u/n
        if i==0:
            p.bg('#CDE8F6','#F2FAFD');p.rr(690,560,280,360,24,'#FFFFFF');p.rr(712,582,236,316,12,'#9ADBF5');p.rr(-20,1420,W+40,600,0,'#A9C7D8')
            for x in(330,770): p.ci(x,1310,150,IN);p.ci(x,1310,122,'#CDE8F6');[p.ln([(x,1310),(x+120*math.cos(a_*.785),1310+120*math.sin(a_*.785))],'#8D9BB3',7) for a_ in range(8)]
            p.rr(300,900,480,420,60,'#C8453C');vesna(p,540,930,.82,'worry',t,hat=False,out='gown',bandage=False,look=0);p.rr(290,1200,500,170,60,'#6FA8DC')
        elif i==1:
            p.bg('#FF9E6B','#FFD98F');m=min(10,1+int(q*1.25*9.99));f=(q*12.5)%1 if m<10 else 0
            p.rr(250,600,580,680,40,'#C9803F');p.rr(230,580,580,680,40,'#FFFFFF');p.rr(230,580,580,170,40,RE);p.rr(230,680,580,70,0,RE);p.tx(g('mo'),520,665,84,'#FFFFFF');p.tx(str(m),520,1000,330,IN);[p.rr(x,540,30,90,14,IN) for x in(350,660)]
            if f: p.rr(230,750,580,510*(1-f),20,'#F3F6FB');
        else:
            p.bg('#8ADCF2','#FFF3C9');p.ci(870,600,85,YE);cloud(p,(250+t*30),660,.7);p.el(200,1290,520,190,'#8FCB6B');p.el(880,1300,560,210,'#79BA5B');p.rr(-20,1330,W+40,700,0,'#8FCB6B')
            [(p.ci(x,1430+24*math.sin(j),16,f),p.ci(x,1430+24*math.sin(j),6,YE)) for j,(x,f) in enumerate(((70,'#FFFFFF'),(190,RE),(330,'#FFFFFF'),(800,RE),(910,'#FFFFFF'),(1010,RE)))]
            x=300+280*q;k=math.sin(u*7);p.ln([(x-40,1220),(x-40-60*k,1420)],IN,58);p.ln([(x+40,1220),(x+40+60*k,1420)],IN,58);p.rr(x-90-60*k,1405,110,44,20,RE);p.rr(x-10+60*k,1405,110,44,20,RE)
            c.save();c.new_path();c.rectangle(0,0,W,1290);c.clip();vesna(p,x,930+12*abs(k),.68,'happy',t,hat=False,out='coat',arms=[((180,330),(300,410+20*k))]);c.restore()
            p.ln([(x+204,1210+14*k),(x+230,1430)],'#6B4630',20)
    else:
        i,u,n=cut(t,d,(.32,.62));q=u/n
        if i==0:
            p.bg('#5B3FA8','#B48BE8');vesna(p,540,1130,.95,'calm',t,out='coat',hat=False,look=16);k=pop(u/.35)
            p.ci(700,900,20*k,'#FFFFFF');p.ci(740,850,30*k,'#FFFFFF');p.at(640,680,k*.98,lambda:(cloud(p,-10,35,1.55),p.tx(g('mem'),0,20,62,'#8D7BC0',mw=420,a=max(0,1-max(0,u-.6)/.5)),p.tx('?',0,10,150,'#5B3FA8',a=min(1,max(0,u-1.0)/.3))))
        elif i==1:
            p.bg('#F3D9A8','#E2B77C');p.rr(120,560,840,860,300,'#FFFFFF');c.save();p.c.new_path();c.arc(540,860,300,math.pi,0);c.arc(540,1120,300,0,math.pi);c.close_path();c.clip();sky(p);clouds(p,.4,0,1);[cloud(p,1150-(t*170+j*420)%1500,720+j*170,.6) for j in range(4)];c.restore()
            vesna(p,540,1080,.84,'happy',t,out='coat',hat=False);p.at(790,1260,pop((u-.25)/.3),lambda:(p.poly([(-50,-60),(-10,-190),(60,-190),(30,-50)],RE),p.ci(0,30,105,'#E5A21A'),p.ci(0,30,84,YE),p.tx('1',0,30,110,'#B87A08')))
            label(p,540,660,pop((u-.35)/.3),g('rec'),z=54)
        else:
            sky(p,'#1C6FD6','#A7DDF8');mount(p,1960,h=200);clouds(p,t+3,1500,8);streaks(p,t);piece(p,520,960+14*math.sin(t*7),.55+.43*ez(q),-.16+.08*math.sin(t*3),'scream',t)
def music(n,st):
    """airy fall: rushing wind, fast arpeggio in E minor, big boom, held breath in the snow, warm major ending"""
    sr=48000;x=np.zeros(n);rng=np.random.default_rng(7);N=lambda m:440*2**((m-69)/12)
    def add(s,y,a):
        i=int(s*sr)
        if 0<=i<n: m=min(n,i+len(y));x[i:m]+=a*y[:m-i]
    def T(dur): return np.arange(int(dur*sr))/sr
    def noise(dur,cut_): y=rng.standard_normal(int(dur*sr));k=max(1,int(sr/cut_));return np.convolve(y,np.ones(k)/k,'same')*math.sqrt(k)
    tot=n/sr;bt=.44;warm=st['walk'][0];q0,qd=st['scream'];soft=st['snow'][0]+st['snow'][1]*.62
    A=[(40,52,55,59,64,67),(36,48,55,60,64,67),(43,50,55,59,62,67),(38,50,54,57,62,66)];M=[(43,55,59,62,67,71),(48,55,60,64,67,72),(40,52,59,64,67,71),(38,54,57,62,66,69)]
    s=0;b=0
    while s<tot:
        C=(M if s>=warm-.5 else A)[(b//8)%4];calm=soft<s<warm
        if b%8==0:
            D=bt*8;q=T(D);e=np.minimum(1,q/.3)*np.minimum(1,(D-q)/.4)
            y=sum(np.sin(2*np.pi*N(m)*q)+.35*np.sin(2*np.pi*N(m)*2.004*q+.3) for m in C[:4]);add(s,y*e,.034)
        for j in range(4 if not calm else 1):
            q=T(.26);f=N(C[[2,4,3,5,4,3,5,2][(b*4+j)%8]]+12);add(s+j*bt/4,np.exp(-q*17)*(np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*3*f*q)*np.exp(-q*30)),.05 if j%2==0 else .034)
        if not calm:
            q=T(.24);add(s,np.exp(-q*16)*np.sin(2*np.pi*(50*q+5*(1-np.exp(-q*28)))),.32)
            q=T(.06);add(s+bt/2,np.exp(-q*70)*rng.standard_normal(len(q)),.035)
        elif b%2==0: q=T(.3);add(s,np.exp(-q*12)*np.sin(2*np.pi*46*q),.24)
        s+=bt;b+=1
    def wind(a,d,g_):
        y=noise(d,700);q=np.arange(len(y))/sr;add(a,y*np.minimum(1,q/.25)*np.minimum(1,(d-q)/.3)*(.7+.3*np.sin(q*5)),g_)
    a,d=st['hook'];wind(0,d*.99,.045)
    a,d=st['fall'];wind(a,d,.07);q=T(d);add(a,np.sin(2*np.pi*(620*q-430/(2*d)*q*q))*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.1),.03)
    a,d=st['cart'];wind(a+d*.56,d*.44,.05);q=T(.4);add(a+d*.24+.33,np.exp(-q*14)*(np.sin(2*np.pi*170*q)+.6*np.sin(2*np.pi*417*q)),.2)
    def boom(s,g_): q=T(2.0);add(s,np.exp(-q*2.6)*np.sin(2*np.pi*(38*q+7*(1-np.exp(-q*12)))),g_);y=noise(1.6,500);q=np.arange(len(y))/sr;add(s,y*np.exp(-q*3.2),g_*.36)
    a,d=st['boom'];boom(a+d*.36,.55);a,d=st['snow'];boom(a+d*.38,.42);wind(a,d*.38,.06)
    a,d=st['end'];wind(a+d*.62,d*.38,.05)
    for k,(a,d) in st.items():
        if a>0: q=T(.3);add(a-.15,np.sin(np.pi*q/.3)*rng.standard_normal(len(q)),.03)
    return x
if __name__=='__main__': kit.main(scene,SRC,music)
