# British Airways 5390. run here: python3 scenes.py en out.mp4 | python3 scenes.py en - sheet.png
import sys,os; sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import kit,film,math,random,numpy as np,cairo
from kit import cut,zoom
from film import W,H,ez,pop,rgb
IN='#2A2150';NV='#3A3F7D';OR='#FF7A3D';YE='#FFD23F';MG='#C2336B';CR='#FFF1DA';SKN='#F2BE94';BR='#B9764C';GR='#8C93B5'
SRC={'en':'True story · Sources: AAIB report 1/92, The Telegraph','tr':'Gerçek hikâye · Kaynak: AAIB raporu 1/92, The Telegraph','az':'Real hadisə · Mənbə: AAIB hesabatı 1/92, The Telegraph'}
L={'alt':{'en':'17,300 ft','tr':'5.300 m','az':'5 300 m'},'low':{'en':'3,000 ft','tr':'900 m','az':'900 m'},'help':{'en':'MAYDAY!','tr':'MAYDAY!','az':'MAYDAY!'},
 'ap':{'en':'AUTOPILOT','tr':'OTOPİLOT','az':'AVTOPİLOT'},'off':{'en':'OFF','tr':'KAPALI','az':'SÖNDÜ'},'ok':{'en':'Right bolt','tr':'Doğru cıvata','az':'Düzgün bolt'},'bad':{'en':'Used','tr':'Takılan','az':'Taxılan'},
 'mo':{'en':'MONTH','tr':'AY','az':'AY'},'gone':{'en':'Is he dead?','tr':'Öldü mü?','az':'Ölüb?'},'hold':{'en':'HOLD ON!','tr':'BIRAKMA!','az':'BURAXMA!'},'diff':{'en':'0.66 mm','tr':'0,66 mm','az':'0,66 mm'},'alive':{'en':'87 / 87 ALIVE','tr':'87 / 87 YAŞIYOR','az':'87 / 87 SAĞDIR'}}
R=random.Random
def label(p,x,y,k,txt,f='#FFFFFF',tc=IN,z=54,mw=760):
    p.font(z);w=min(mw,p.c.text_extents(txt).x_advance);p.at(x,y,k,lambda:(p.rr(-w/2-36,-54,w+72,108,34,f),p.tx(txt,0,0,z,tc,mw=mw)))
def cloud(p,x,y,s,f='#FFFFFF',a=1):
    c=p.c;c.save();c.translate(x,y);c.scale(s,s);c.push_group();p.rr(-230,-20,460,64,32,f);p.ci(-60,-40,84,f);p.ci(60,-24,62,f);p.rr(-120,30,300,46,23,f);c.pop_group_to_source();c.paint_with_alpha(a);c.restore()
def clouds(p,t,sp,n=6,seed=2,a=.9,f='#FFFFFF',y0=450,y1=1900,s=1):
    r=R(seed)
    for i in range(n): z=.6+r.random()*.8;y=r.uniform(y0,y1);cloud(p,-350+(t*sp*z+r.random()*1800)%1800,y,z*s,f,a)
def wind(p,t,n=18,a=.6,sp=2600,y0=440,y1=1900,f='#FFFFFF',d=1):
    r=R(5)
    for i in range(n):
        y=r.uniform(y0,y1);x=(t*sp*(.7+.6*r.random())+r.random()*1700)%1700-300;x=x if d>0 else 1080-x;w=r.uniform(120,300);p.ln([(x,y),(x+w,y)],f,7,a)
def face(p,mood,t,look=0,brow='#4A2B1C',ink='#3A1E22'):
    bl=(t%2.7)<.1 and mood in('calm','worry','happy')
    for q in(-1,1):
        x=q*60
        if mood in('out','happy') or bl:
            p.arc(x,2 if mood=='out' else 12,27,*((math.pi*.12,math.pi*.88) if mood=='out' else (math.pi*1.1,math.pi*1.9)),ink,10)
        elif mood=='strain': p.ln([(x+q*28,-22),(x-q*24,2),(x+q*28,24)],ink,11)
        else:
            r=49 if mood=='shock' else 42;p.ci(x,0,r,'#FFFFFF');p.ci(x+look,4,r*.5,'#4B3A8C');p.ci(x+look+7,-6,r*.17,'#FFFFFF')
        d={'shock':-14,'worry':-13,'strain':14,'calm':0,'happy':-4,'out':-4}[mood];p.ln([(x-28*q,-68+d),(x+28*q,-68-d)],brow,14)
    if mood=='shock': p.el(0,108,34,42,'#7A1F2B');p.el(0,130,20,15,'#F07A82')
    elif mood=='strain': p.rr(-46,78,92,44,18,'#7A1F2B');p.rr(-40,84,80,32,10,'#FFFFFF');[p.ln([(k,84),(k,115)],'#D8D2DC',4) for k in(-18,2,22)]
    elif mood=='worry': p.arc(0,122,28,math.pi*1.15,math.pi*1.85,'#7A1F2B',10)
    elif mood=='happy': c=p.c;c.new_path();c.arc(0,76,46,0,math.pi);c.close_path();p.col('#7A1F2B');c.fill();p.rr(-32,76,64,14,5,'#FFFFFF')
    elif mood=='out': p.el(0,98,20,14,'#7A1F2B')
    else: p.ln([(-22,96),(22,96)],'#7A1F2B',10)
WHO={'cap':(SKN,'#F0C24B','#B98524'),'st1':('#EDB287','#5A3524','#5A3524'),'st2':(BR,'#211A2B','#211A2B'),'cop':('#F6CBA8','#C4552D','#8E3517')}
def head(p,who,mood,t,look=0,blow=0,cold=0,cap=False,phones=False,band=False):
    """face centre at 0,0; hair blows 'up' (away from the neck) when blow>0"""
    sk,hr,br=WHO[who]
    if blow:
        for j in range(8): a=-140+j*40;p.poly([(a-38,-70),(a+38,-70),(a*1.1+22*math.sin(t*19+j),-215-65*blow*(1+.5*math.sin(j*2.1))+16*math.sin(t*23+j*2))],hr)
    p.ci(-164,18,32,sk);p.ci(164,18,32,sk);p.el(0,4,168,172,sk)
    c=p.c;c.save();c.new_path();c.arc(0,0,250,math.pi,0);c.close_path();c.clip();c.new_path();p.el(0,-14,172,162,hr);c.restore()
    p.el(0,22,150,82,sk) ; p.el(0,40,146,110,sk)
    if who=='st1': p.el(-50,-84,90,38,hr);p.el(70,-92,80,30,hr)
    if who=='st2': [p.ci(-120+j*48,-122-22*math.sin(j*.63),44,hr) for j in range(6)]
    if who=='cop': p.poly([(-150,-70),(150,-90),(60,-150),(-80,-150)],hr);p.el(-60,-82,90,30,hr)
    if who=='cap': p.el(40,-84,110,30,hr)
    p.el(-108,58,28,17,'#7FB4F0' if cold>.5 else '#FF8E7E',.6);p.el(108,58,28,17,'#7FB4F0' if cold>.5 else '#FF8E7E',.6)
    p.ln([(-5,44),(7,46)],br if who=='st2' else '#D9936A',12);face(p,mood,t,look,br)
    if cold:
        for x,h in((-88,46),(-52,30),(48,34),(84,50)): p.poly([(x-13,-60),(x+13,-60),(x,-60+h*cold)],'#DDF3FF')
        p.el(0,-138,120,26,'#F2FBFF',.9*cold)
    if cap: p.el(0,-108,196,40,'#171233');p.rr(-172,-216,344,110,50,NV);p.rr(-168,-140,336,30,12,YE);p.ci(0,-172,22,YE)
    if phones: p.arc(0,-10,186,math.pi*1.02,math.pi*1.98,IN,22);p.rr(-212,-34,62,112,28,IN);p.rr(150,-34,62,112,28,IN);p.ln([(-170,70),(-130,128),(-54,136)],IN,12);p.ci(-50,136,17,IN)
    if band: p.rr(60,-126,96,34,10,'#FFFFFF');p.rr(96,-120,22,22,4,MG)
def person(p,x,y,s,who,mood,t,arms=(),shake=0,bob=5,rot=0,body=True,sling=False,**k):
    c=p.c;c.save();c.translate(x+shake*math.sin(t*47),y+bob*math.sin(t*2.4));c.rotate(rot+.025*math.sin(t*1.7));c.scale(s,s);sk=WHO[who][0];v=who in('st1','st2')
    sl='#5FA8D8' if sling else '#FFFFFF' if who!='st2' else '#FFE3EC'
    if body:
        p.rr(-48,130,96,110,34,'#D9936A' if who!='st2' else '#965B37');p.rr(-205,210,410,600,120,sl)
        if v: p.poly([(-150,214),(-60,206),(0,400),(60,206),(150,214),(165,820),(-165,820)],MG);[p.ci(0,450+j*70,13,YE) for j in range(4)];p.poly([(-62,226),(62,226),(38,280),(-38,280)],IN)
        elif not sling:
            p.poly([(-26,226),(26,226),(38,470),(0,520),(-38,470)],NV)
            for q in(-1,1): p.rr(q*150-46,214,92,34,10,NV);[p.rr(q*150-34+m*22,218,10,26,3,YE) for m in range(4 if who=='cap' else 3)]
        p.poly([(-70,206),(0,250),(-46,292)],'#FFFFFF');p.poly([(70,206),(0,250),(46,292)],'#FFFFFF')
    for a,b in arms: p.ln([a,((a[0]+b[0])/2+(26 if b[0]>a[0] else -26),(a[1]+b[1])/2+24),b],sl,64);p.ci(b[0],b[1],42,sk)
    if sling: p.ln([(150,235),(-110,400)],CR,30);p.rr(-150,360,330,110,50,CR);p.rr(120,372,100,86,40,'#FFFFFF');p.ci(224,415,34,SKN);p.ln([(-110,440),(140,440)],'#D9C7A0',8)
    head(p,who,mood,t,**k);c.restore()
def nose(p,x,y,s,t,rot=0,captain='shock',inside='strain',shake=0,hole=True):
    """front of the airliner, nose to the left; captain folded back over the roof"""
    c=p.c;c.save();c.translate(x+shake*math.sin(t*43),y+shake*math.sin(t*37));c.rotate(rot);c.scale(s,s)
    c.new_path();c.move_to(1500,-190);c.line_to(-150,-190);c.line_to(-330,20);c.curve_to(-480,50,-560,120,-560,180);c.curve_to(-560,290,-380,350,-150,350);c.line_to(1500,350);c.close_path();p.col('#FDFBFF');c.fill_preserve()
    c.save();c.clip();p.rr(-700,190,2300,220,0,NV);p.rr(-700,172,2300,24,0,OR);p.ci(-560,180,70,IN)
    p.c.restore();c.new_path()
    p.poly([(-318,14),(-168,-164),(-60,-164),(-60,14)],IN)
    if hole: p.poly([(-318,14),(-168,-164),(-150,-164),(-215,-60),(-262,14)],'#150F2E')
    else: p.poly([(-296,4),(-172,-146),(-160,-146),(-160,4)],'#8FE0F5')
    p.rr(-134,-146,112,150,20,'#FFD9A0')                                  # side window with the steward
    c.save();c.new_path();c.rectangle(-134,-146,112,150);c.clip();c.translate(-78,-60);c.scale(.36,.36)
    if inside: p.rr(-190,190,380,300,60,MG);head(p,'st1',inside,t)
    c.restore();p.ln([(-134,-146),(-22,-146),(-22,4),(-134,4),(-134,-146)],IN,14)
    p.rr(60,-120,130,380,26,'#E7E4F3');p.rr(92,-84,66,80,24,'#8FE0F5')
    for j in range(8): p.rr(270+j*130,-90,74,100,34,'#8FE0F5')
    if hole and captain:
        w=10*math.sin(t*15)
        p.ln([(-232,-40),(-215,-170),(-140,-262)],NV,130)                  # hips
        p.ln([(-180,-235),(-60,-300+w*.4),(60,-310+w)],'#FFFFFF',150);p.ln([(-190,-262),(-150,-196)],IN,26)
        for a_,b_,cc in(((40,-350),(230,-470+2*w),(390,-455-3*w)),((60,-262),(250,-232-w),(420,-250+3*w))): p.ln([a_,b_,cc],'#FFFFFF',56);p.ci(cc[0]+16,cc[1],36,SKN)
        p.ln([(70,-306),(140,-312)],'#D9936A',70);p.poly([(40,-330),(40,-290),(-90,-240+w),(-110,-290+w)],NV)
        c.save();c.translate(235,-338+w);c.rotate(math.radians(78));c.scale(.86,.86);head(p,'cap',captain,t,blow=1);c.restore()
    c.restore()
def plane(p,x,y,s,rot=0,gear=False,hang=True,t=0):
    """rear-engined T-tail airliner seen from the side, nose left"""
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if gear:
        for gx in(-330,60,110): p.ln([(gx,70),(gx,128)],GR,14);p.ci(gx,140,26,IN)
    p.poly([(330,-60),(470,-270),(570,-270),(500,-50)],OR);p.poly([(430,-285),(640,-285),(620,-250),(440,-250)],NV)
    c.new_path();c.move_to(-420,-74);c.line_to(400,-74);c.line_to(560,-40);c.line_to(400,74);c.line_to(-420,74);c.curve_to(-560,74,-560,0,-470,-30);c.close_path();p.col('#FDFBFF');c.fill();p.rr(-500,26,960,18,8,OR)
    p.poly([(-468,-32),(-420,-70),(-372,-70),(-372,-32)],IN)
    for j in range(13): p.rr(-310+j*46,-40,24,34,10,'#8FE0F5')
    p.rr(270,-58,190,70,34,NV);p.rr(262,-50,24,54,10,GR);p.poly([(-60,34),(90,34),(230,130),(150,130)],GR)
    if hang: q=5*math.sin(t*20);p.ln([(-436,-58),(-410,-112),(-360,-120+q)],'#FFFFFF',34);p.ln([(-370,-120+q),(-300,-130-q)],'#FFFFFF',14);p.ci(-338,-124+q,27,SKN);p.ci(-326,-132+q,22,'#F0C24B')
    c.restore()
def cockpit(p,t,sp=1.0,col=('#3F4C8F','#2A2F66')):
    """inside, side view: the hole is upper right"""
    p.bg(*col)
    for j in range(5): p.rr(40+j*130,520,84,300,20,'#4E5BA3');[p.ci(82+j*130,560+m*60,13,['#FF6B6B',YE,'#6EE7B0','#8FE0F5'][(j+m)%4]) for m in range(5)]
    c=p.c;pts=[(640,470),(1100,440),(1100,900),(940,960),(700,900),(600,700)]
    p.poly([(540+(a-540)*1.05,700+(b-700)*1.08) for a,b in pts],'#C9CCE6');c.save();c.new_path();[c.line_to(*q) for q in pts];c.close_path();c.clip();p.rr(500,400,700,700,0,'#7CCBF2');clouds(p,t,900,5,y0=460,y1=940,s=.6);wind(p,t,9,.8,y0=450,y1=950);c.restore()
    for q in(0,1,3,4,5): p.ci(540+(pts[q][0]-540)*1.03 if pts[q][0]<1080 else 1050,700+(pts[q][1]-700)*1.05,10,'#8088B8')
    p.poly([(760,1230),(1100,1120),(1100,1940),(700,1940)],IN);p.rr(790,1250,320,50,16,'#4E5BA3');[p.ci(850+j*80,1330,28,'#0F0B24') for j in range(3)];[p.ln([(850+j*80,1330),(850+j*80+18*math.cos(t*3+j),1330+18*math.sin(t*3+j))],YE,6) for j in range(3)]
def papers(p,t,n=9,sp=1100):
    r=R(5);c=p.c
    for j in range(n):
        v=(r.random()+t*sp/1300)%1;x=-60+1000*v;y=(560+r.random()*800)*(1-v)+700*v;c.save();c.translate(x,y);c.rotate(t*7+j);k=1-.4*v;p.rr(-30*k,-38*k,60*k,76*k,6,['#FFFFFF',CR,'#CFE6FF'][j%3]);[p.ln([(-16*k,-14*k+m*14),(16*k,-14*k+m*14)],GR,4) for m in range(2)];c.restore()
def legs(p,t,kick=0,dy=0,out=0,belt=True):
    """captain's legs coming in from the hole; ends at two shoes"""
    for q in(1,-1):
        k=kick*math.sin(t*13+(0 if q>0 else 2.2));hx,hy=850+out,700+q*26;kx,ky=690+out*.8,790+q*44+30*k;ax,ay=560+out*.7+30*k,960+q*50+70*k+dy
        p.ln([(hx,hy),(kx,ky),(ax,ay)],NV if q<0 else '#2D3168',92);p.ln([(ax,ay),(ax-12,ay+42)],'#F2F2F7',62)
        c=p.c;c.save();c.translate(ax-20,ay+84);c.rotate(.3+.3*k);p.rr(-104,-34,160,68,32,'#171233');p.rr(-104,20,160,18,8,'#5D5788');c.restore()
    if belt: p.ln([(858+out,644),(858+out,770)],'#171233',34);p.rr(842+out,690,34,40,6,YE)
def hug(p,a,b,sl,sk): p.ln([a,((a[0]+b[0])/2-10,max(a[1],b[1])+30),b],sl,70);p.ci(b[0],b[1],46,sk);[p.ln([(b[0]-6,b[1]-24+m*17),(b[0]+30,b[1]-28+m*17)],'#00000022' if False else '#C98F66' if sk!=BR else '#8A5230',6) for m in range(4)]
def dial(p,x,y,s,a,txt):
    def d():
        p.ci(0,0,300,IN);p.ci(0,0,262,CR);[p.ln([(math.cos(j*math.pi/6)*205,math.sin(j*math.pi/6)*205),(math.cos(j*math.pi/6)*242,math.sin(j*math.pi/6)*242)],IN,12) for j in range(12)]
        p.ln([(0,0),(180*math.cos(a),180*math.sin(a))],OR,24);p.ci(0,0,28,IN);p.rr(-170,70,340,104,24,IN);p.tx(txt,0,122,62,YE,mw=300)
    p.at(x,y,s,d)
SKY=('#FF8F5A','#FFD9A0')
def outside(p,t,sky=('#3B7BE0','#FFC9A3')): p.bg(*sky);clouds(p,t,1100,7,y0=500,y1=1900);wind(p,t,18)
def scene(p,id,t,d,l):
    g=lambda k:L[k][l];c=p.c
    if id=='hook':
        i,u,n=cut(t,d,(.36,.7));q=u/n
        if i==0: outside(p,t);zoom(c,q,1.0,1.08,540,950);nose(p,520,1110,1.0,t,.04+.02*math.sin(t*3),'shock',shake=4)
        elif i==1: outside(p,t,('#5B3FA8','#FF9E7A'));plane(p,560-30*q,900+16*math.sin(t*3),.9,-.05,t=t);label(p,540,1230,pop((u-.1)/.3),g('alt'),YE,z=80)
        else:
            outside(p,t+2);zoom(c,q,1.0,1.1,540,930);w=16*math.sin(t*15)
            c.save();c.translate(560,930);c.rotate(math.radians(40));c.scale(1.45,1.45);p.rr(-46,130,92,120,34,'#D9936A');p.rr(-190,205,380,900,120,'#FFFFFF');p.poly([(-26,226),(26,226),(60+w,440),(0+w,500),(-20+w,440)],NV)
            for q_ in(-1,1): p.ln([(q_*170,290),(q_*300,150+w),(q_*285,-30-w)],'#FFFFFF',70);p.ci(q_*283,-64-w,46,SKN)
            head(p,'cap','shock',t,blow=1.3);c.restore()
    elif id=='window':
        i,u,n=cut(t,d,(.3,.72));q=u/n
        if i==0: p.bg('#FF9A62','#FFE2AE');p.ci(790,760,120,'#FFF3C9');clouds(p,t,240,5,f='#FFF6E8');plane(p,620-120*q,1010-60*q,.86,.1,hang=False,t=t);p.rr(-20,1700,W+40,300,0,'#5F9E63')
        elif i==1:
            p.bg('#FFB37A','#FFE2AE');p.rr(-20,520,W+40,560,0,'#4E5BA3');p.rr(70,570,430,440,60,'#8FE0F5');p.rr(580,570,430,440,60,'#8FE0F5');s_=7*math.sin(t*60) if q>.4 else 0
            c.save();c.new_path();c.rectangle(70,570,430,440);c.rectangle(580,570,430,440);c.clip();clouds(p,t,300,5,y0=580,y1=1000,s=.6);c.restore()
            for x in(70,580): [p.ci(x+18+j*98,588,9,GR) for j in range(5)];[p.ci(x+18+j*98,992,9,GR) for j in range(5)]
            p.rr(-20,1080,W+40,900,0,IN);person(p,290,1060,.78,'cap','calm' if q<.45 else 'shock',t,cap=q<.45,look=-6,shake=0 if q<.45 else 5);person(p,790,1060,.78,'cop','calm' if q<.55 else 'shock',t+1,phones=True,look=-14)
            if q>.4:
                k=ez((q-.4)/.6)
                for (x0,y0),(x1,y1) in(((290,620),(180,760)),((290,620),(400,730)),((290,620),(300,860)),((290,620),(150,610)),((290,620),(460,600))): p.ln([(x0,y0),(x0+(x1-x0)*k,y0+(y1-y0)*k)],'#FFFFFF',9)
        else:
            s_=16*(1-q)*math.sin(t*66);c.translate(s_,s_);outside(p,t);nose(p,560,1130,.95,t,0,None,'shock',shake=5);k=ez(u/.7)
            c.save();c.translate(330+520*k,980-430*k);c.rotate(4*k);p.poly([(-70,70),(-20,-80),(80,-70),(70,70)],'#8FE0F5',.95);p.ln([(-70,70),(-20,-80),(80,-70),(70,70),(-70,70)],IN,14);c.restore()
            r=R(8)
            for j in range(16): a=r.uniform(-1.6,.2);v=r.uniform(150,800)*k;p.ci(330+v*math.cos(a),960+v*math.sin(a),9,GR)
    elif id=='grab':
        i,u,n=cut(t,d,(.27,.55,.79));q=u/n
        if i==0:
            cockpit(p,t);papers(p,t,12);k=ez(q);c.save();c.translate(480+380*k,1010-300*k);c.rotate(.9*k);c.scale(1-.25*k,1-.25*k)
            for s_ in(-1,1): p.ln([(s_*60,420),(s_*90-60*k,620)],NV,96)
            p.rr(-150,380,300,140,50,NV);c.restore();person(p,480+380*k,1010-300*k,.75-.2*k,'cap','shock',t,rot=.9*k,blow=.9,arms=[((-190,290),(-330,120)),((190,290),(330,110))])
        elif i==1: outside(p,t);zoom(c,q,1.1,1.0,540,950);nose(p,520,1110,1.0,t,.02*math.sin(t*3),'shock','shock',shake=5)
        elif i==2:
            cockpit(p,t);papers(p,t,7);legs(p,t,.3);x=250-260*(1-ez(u/.3));person(p,x,960,.85,'st1','strain',t,shake=4);k=ez((u-.2)/.2)
            hug(p,(x+130,1200),(x+200+(790-x-200)*k,1100-380*k),'#FFFFFF','#EDB287')
        else: cockpit(p,t);c.translate(-480*1.0,-380);c.scale(1.45,1.45);legs(p,t,.2);person(p,470,930,.62,'st1','strain',t,shake=5);hug(p,(560,1090),(812,700),'#FFFFFF','#EDB287');hug(p,(540,1130),(800,790),'#FFFFFF','#EDB287')
    elif id=='dive':
        i,u,n=cut(t,d,(.2,.42,.68));q=u/n
        if i==0:
            p.bg('#1D1740','#38306E');on=q<.45
            p.rr(120,640,840,560,50,'#0F0B24');p.rr(150,670,780,500,40,'#4E5BA3');p.tx(g('ap'),540,790,84,'#FFFFFF',mw=700);p.at(540,1000,1 if on else 1.0+.12*math.sin(t*22),lambda:(p.rr(-250,-85,500,170,50,'#3ED598' if on else '#FF4D5E'),p.tx('ON' if on and l=='en' else ('AÇIK' if l=='tr' else 'AÇIQ') if on else g('off'),0,0,84,'#FFFFFF',mw=430)))
        elif i==1: p.bg('#3B7BE0','#FFC9A3');c.save();c.translate(540,960);c.rotate(-.5);c.translate(-540,-960);clouds(p,t,1500,8,y0=100,y1=2000);wind(p,t,26,sp=3400,y0=0,y1=2100);c.restore();plane(p,590-70*q,860+150*q,.85,-.42,t=t);p.ln([(170,560),(170,1330)],'#FFFFFF',14);y=600+680*q;p.poly([(110,y),(230,y),(170,y+80)],OR)
        elif i==2:
            p.bg('#B3315F','#FF8A5C');wind(p,t,16);person(p,540,1010,1.0,'cop','shock',t,phones=True,shake=4,look=-8);p.ln([(230,1400),(300,1330)],IN,1)
            k=pop((u-.1)/.25);p.at(540,650,k,lambda:(p.poly([(-60,40),(40,40),(-10,120)],'#FFFFFF'),p.rr(-300,-80,600,150,60,'#FFFFFF'),p.tx(g('help'),0,-5,88,'#D9304F',mw=520)))
        else:
            p.bg('#5B1E4B','#B3315F');wind(p,t,30,.75,3200);person(p,330,1060,.85,'cop','worry',t,phones=True,look=16)
            p.at(760,780,pop(u/.3),lambda:(p.rr(-210,-130,420,260,60,'#FFFFFF'),[p.ln([(-150+j*30,-(20+60*abs(math.sin(t*31+j*1.7)))),(-150+j*30,20+60*abs(math.sin(t*31+j*1.7)))],GR,13) for j in range(11)]))
            if u>.5: p.at(760,780,pop((u-.5)/.25),lambda:(p.ln([(-95,-95),(95,95)],'#FF4D5E',34),p.ln([(95,-95),(-95,95)],'#FF4D5E',34)))
    elif id=='frost':
        i,u,n=cut(t,d,(.3,.6));q=u/n
        if i==0: p.bg('#2C6FB8','#BFE6FA');wind(p,t,26,.7);zoom(c,q,1.0,1.08,540,960);person(p,540,960,1.25,'st1','strain',t,shake=6,cold=ez(u/.8));r=R(3);[p.ci((r.random()*1200+t*900*(.6+r.random()))%1150-30,r.uniform(450,1900),r.uniform(6,13),'#FFFFFF',.9) for j in range(40)]
        elif i==1:
            cockpit(p,t,col=('#4A7FB8','#2A3F7D'));papers(p,t,4);o=70*ez((u-.2)/.5);legs(p,t,.15,out=o);person(p,270,980,.85,'st1','strain',t,shake=5,cold=1);hug(p,(400,1200),(700+o,800),'#FFFFFF','#A9C4E0')
            if u>.2: k=pop((u-.2)/.3);p.at(800,1130,k,lambda:(p.ln([(-110,0),(60,0)],YE,34),p.poly([(50,-60),(130,0),(50,60)],YE)))
        else:
            cockpit(p,t);legs(p,t,.1,out=70);person(p,190,850,.62,'st1','strain',t+1,cold=1);x=250-330*(1-ez(u/.35));person(p,x,1120,.8,'st2','strain',t,shake=3)
            for q_ in(-1,1): hug(p,(x+140,1330+q_*20),(585+30*math.sin(t*6),975+q_*50),'#FFE3EC',BR)
    elif id=='dead':
        i,u,n=cut(t,d,(.52,));q=u/n
        if i==0: p.bg('#241B4F','#5D4B8F');wind(p,t,12,.3);person(p,290,1010,.8,'st1','worry',t,cold=1,look=18);person(p,790,1010,.8,'st2','worry',t+1,look=-18);label(p,540,650,pop((u-.25)/.3),g('gone'),z=66)
        else:
            p.bg(OR,'#FFC46B');wind(p,t,16);zoom(c,q,1,1.1,540,900);j=6*math.sin(t*40);c.translate(0,j)
            for q_ in(-1,1):
                y=850+q_*125;p.ln([(1200,y-130),(640,y)],NV,150);p.ln([(600,y+8),(520,y+22)],'#F2F2F7',120);p.rr(250,y-46,290,130,60,'#171233')
                p.ln([(120,1500),(330,1290+q_*30),(560,y+20)],'#FFE3EC' if q_<0 else '#FFE3EC',96);p.ci(568,y+14,76,BR);[p.ln([(545,y-34+m*32),(622,y-40+m*32)],'#8A5230',9) for m in range(4)]
            c.identity_matrix();label(p,540,1300,pop((u-.2)/.25),g('hold'),YE,z=80)
    elif id=='kick':
        i,u,n=cut(t,d,(.45,));q=u/n
        if i==0: outside(p,t,('#3B8F7A','#FFE2AE'));p.el(300,1900,900,300,'#5F9E63');p.el(950,1920,700,260,'#79B86B');plane(p,600,1180,.62,-.12,t=t);dial(p,540,780,.8*pop(u/.3)+.001,-math.pi/2-2.2*(1-ez(q)),g('low'))
        else:
            cockpit(p,t,col=('#F29A4B','#B3315F'));legs(p,t,1.0,out=30);person(p,200,1080,.75,'st2','shock',t,look=22,shake=3);[hug(p,(310,1290+q_*20),(585+30*math.sin(t*13+(0 if q_>0 else 2.2)),985+q_*50+60*math.sin(t*13+(0 if q_>0 else 2.2))),'#FFE3EC',BR) for q_ in(1,-1)]
            for j in range(5): a=1.9+j*.42;p.ln([(560+175*math.cos(a),1040+175*math.sin(a)),(560+(235+20*math.sin(t*14))*math.cos(a),1040+235*math.sin(a))],YE,16)
            p.at(420,650,pop((u-.2)/.25),lambda:(p.ci(0,0,90,YE),p.tx('!',0,0,140,IN)))
    elif id=='land':
        i,u,n=cut(t,d,(.33,.62));q=u/n
        if i==0:
            p.bg('#FF9A62','#FFE9BE');p.ci(250,720,95,'#FFF7DC');clouds(p,t,120,4,f='#FFF6E8',y0=500,y1=900);p.el(540,1380,900,120,'#5F9E63');p.rr(-20,1370,W+40,700,0,'#565A7D');[p.rr((j*330-0+t*900)%1650-300,1640,190,24,8,'#FFFFFF') for j in range(5)]
            k=ez(q*1.6);plane(p,620-70*q,1060+235*k-0,.85,.12*(1-k),gear=True,t=t)
            if k>.93: [p.ci(700+j*70+40*math.sin(t*9+j),1410-10*j,26+9*j,'#FFFFFF',.55) for j in range(5)]
        elif i==1:
            p.bg('#2AA587','#A8E6B8');r=R(2);sk=[SKN,BR,'#F6CBA8','#EDB287','#8F5A3A'];hr=['#5A3524','#211A2B','#F0C24B','#C4552D','#8C93B5']
            for j in range(87):
                x=108+(j%11)*86;y=600+(j//11)*88;k=pop((u-.02*(j%11)-.05*(j//11))/.25);a=r.randrange(5);b=r.randrange(5);p.at(x,y+4*math.sin(t*5+j),k,lambda:(p.ci(0,-7,36,hr[b]),p.ci(0,3,31,sk[a]),p.ci(-11,2,4,IN),p.ci(11,2,4,IN),p.arc(0,9,10,.3,math.pi-.3,IN,4)))
            label(p,540,1335,pop((u-.6)/.3),g('alive'),'#FFFFFF','#157A60',z=66)
        else:
            p.bg('#BFE3F7','#EAF6FD');p.rr(120,560,330,340,24,'#FFFFFF');p.rr(142,582,286,296,14,'#FFC46B');p.ci(290,740,60,'#FFF3C9');p.rr(690,600,220,220,30,'#FFFFFF');p.rr(780,630,40,160,8,MG);p.rr(720,690,160,40,8,MG);p.rr(-20,1300,W+40,800,0,'#8DBBD8');p.rr(170,760,740,560,90,'#FFD9A0')
            person(p,540,860,.95,'cap','calm' if q<.5 else 'happy',t,band=True,sling=True)
    elif id=='bolts':
        i,u,n=cut(t,d,(.2,.56));q=u/n
        def bolt(x,y,w,col,k=1):
            def f():
                p.poly([(-125,-250),(125,-250),(w,-170),(-w,-170)],col);p.rr(-w,-172,2*w,410,10,col);p.rr(-60,-246,120,16,5,'#5D5788');[p.ln([(-w-7,-60+m*36),(w+7,-78+m*36)],'#5D5788',9) for m in range(9)]
            p.at(x,y,k,f)
        if i==0: p.bg('#3A2A78','#7B4FC0');c.save();c.translate(540,940);c.rotate(.5+q*.6);p.at(0,0,1.25*pop(u/.3)+.001,lambda:None);bolt(0,0,58,'#D5D8EA',1.25*pop(u/.3)+.001);c.restore()
        elif i==1:
            p.bg('#4E5BA3','#8F9BD8');p.poly([(170,560),(910,560),(980,1330),(100,1330)],'#C9CCE6');p.poly([(250,650),(830,650),(880,1240),(200,1240)],'#8FE0F5');cloud(p,560,930,.8)
            pts=[(210+j*33,605) for j in range(21)]+[(150+j*39,1286) for j in range(21)]+[(208-3.6*j,655+j*30) for j in range(21)]+[(872+3.6*j,655+j*30) for j in range(21)]
            m=int(84*ez(q*1.35))
            for j,(x,y) in enumerate(pts): p.ci(x,y,13,'#FF4D5E' if j<m else '#8088B8');p.ln([(x-6,y),(x+6,y)],'#FFFFFF',4)
            p.at(540,950,1,lambda:(p.rr(-190,-110,380,220,60,IN),p.tx(str(m),0,0,170,YE)))
        else:
            p.bg('#FF8A5C','#FFD08A');bolt(310,930,66,'#DDE0F0');bolt(770,930,57,'#FF8E9A');label(p,310,1250,1,g('ok'),'#1E9E74','#FFFFFF',z=46,mw=360);label(p,770,1250,1,g('bad'),'#D9304F','#FFFFFF',z=46,mw=360)
            label(p,540,570,pop((u-.25)/.3),g('diff'),IN,YE,z=80)
    else:
        i,u,n=cut(t,d,(.28,.58));q=u/n
        if i==0:
            p.bg('#1FA2B8','#A5E8E0');m=min(5,1+int(q*6));p.rr(250,600,580,680,40,'#12707F');p.rr(230,580,580,680,40,'#FFFFFF');p.rr(230,580,580,170,40,OR);p.rr(230,680,580,70,0,OR);p.tx(g('mo'),520,665,84,'#FFFFFF');p.tx(str(m),520,1000,330,IN);[p.rr(x,540,30,90,14,IN) for x in(350,660)]
        elif i==1: p.bg('#1FA2B8','#FFE2AE');p.ci(840,620,85,'#FFF7DC');clouds(p,t,160,4,y0=520,y1=800);p.rr(-20,1440,W+40,500,0,'#565A7D');person(p,540,960,1.0,'cap','happy',t,cap=True,arms=[((190,310),(330,90+30*math.sin(t*9)))])
        else:
            p.bg('#4E5BA3','#2A2F66');p.rr(90,520,900,560,90,'#C9CCE6');c.save();c.new_path();c.rectangle(130,560,820,480);c.clip();p.rr(130,560,820,480,0,'#3B9BE0');clouds(p,t,260,6,y0=570,y1=1030,s=.8);c.restore();[p.ci(150+j*78,540,10,'#3ED598') for j in range(11)];p.rr(526,560,28,480,0,'#C9CCE6')
            person(p,540,1010,.95,'cap','happy',t,cap=True);p.rr(-20,1395,W+40,600,0,IN);p.arc(540,1400,150,math.pi*1.05,math.pi*1.95,'#171233',40);[p.ci(120+j*210,1700,46,'#4E5BA3') for j in range(5)]
def music(n,st):
    """tight cockpit pulse in D minor: bass eighths, ticking, alarm on the dive, one held breath, bright D major after the kick"""
    sr=48000;x=np.zeros(n);rng=np.random.default_rng(11);N=lambda m:440*2**((m-69)/12);T=lambda d:np.arange(int(d*sr))/sr
    def add(s,y,a):
        i=int(s*sr)
        if 0<=i<n: m=min(n,i+len(y));x[i:m]+=a*y[:m-i]
    def noise(d,k_): k=max(1,int(sr/k_));return np.convolve(rng.standard_normal(int(d*sr)),np.ones(k)/k,'same')*math.sqrt(k)
    bt=.4;warm=st['kick'][0]+st['kick'][1]*.45;h0=st['dead'][0];s=0;b=0
    A=[(38,57,62,65),(34,58,62,65),(41,57,60,65),(36,55,60,64)];M=[(38,57,62,66),(43,59,62,67),(35,59,62,66),(45,57,61,64)]
    while s<n/sr:
        w=s>=warm;C=(M if w else A)[(b//8)%4];hush=h0<s<warm
        if b%8==0: q=T(bt*8);e=np.minimum(1,q/.2)*np.minimum(1,(bt*8-q)/.5);add(s,e*sum(np.sin(2*np.pi*N(m)*q)+.3*np.sin(2*np.pi*N(m)*1.003*q) for m in C[1:]),.035)
        for j in range(2): q=T(.19);f=N(C[0]);add(s+j*bt/2,np.exp(-q*11)*(np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q)+.25*np.sin(6*np.pi*f*q)),.07 if hush else .15)
        for j in range(4): q=T(.03);add(s+j*bt/4,np.exp(-q*160)*np.sin(2*np.pi*(2400 if j%4==0 else 1800)*q),.03)
        if not hush:
            q=T(.22);add(s,np.exp(-q*17)*np.sin(2*np.pi*(52*q+5*(1-np.exp(-q*30)))),.33 if b%2==0 else .16)
            if b%2: q=T(.12);add(s,np.exp(-q*32)*rng.standard_normal(len(q)),.045)
            for j,m in enumerate((3,2,1,2)): q=T(.22);f=N(C[m]+12);add(s+j*bt/4,np.exp(-q*19)*(np.sin(2*np.pi*f*q)+.3*np.sin(4*np.pi*f*q)),.045 if w else .026)
        s+=bt;b+=1
    def wnd(a,d,g_): y=noise(d,900);q=np.arange(len(y))/sr;add(a,y*np.minimum(1,q/.12)*np.minimum(1,(d-q)/.3)*(.75+.25*np.sin(q*7)),g_)
    a,d=st['hook'];wnd(0,d,.06);a,d=st['grab'];wnd(a,d,.045);a,d=st['window'];q=T(1.6);add(a+d*.72,np.exp(-q*3)*np.sin(2*np.pi*(40*q+8*(1-np.exp(-q*14)))),.5);wnd(a+d*.72,d*.28,.12)
    a,d=st['dive'];wnd(a+d*.2,d*.8,.05)
    for k in range(3): q=T(.16);add(a+d*.1+k*.26,np.minimum(1,(.16-q)/.02)*np.sin(2*np.pi*(880 if k%2 else 660)*q),.07)
    a,d=st['dead'];q=T(.3)
    for k in range(int(d/.8)): add(a+k*.8,np.exp(-q*16)*np.sin(2*np.pi*48*q),.4);add(a+k*.8+.2,np.exp(-q*18)*np.sin(2*np.pi*44*q),.28)
    for k,(a,d) in st.items():
        if a>0: q=T(.28);add(a-.14,np.sin(np.pi*q/.28)*rng.standard_normal(len(q)),.03)
    return x
if __name__=='__main__': kit.main(scene,SRC,music)
