# Man overboard, Gulf of Mexico 2022. run here: python3 scenes.py en out.mp4 | python3 scenes.py en - sheet.png
import sys,os; sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import kit,film,math,random,numpy as np,cairo
from kit import cut
from film import P,W,H,ez,pop,rgb
from cine import *
SRC={'en':'True story, cartoon. Sources: ABC News, CBS News, CNN, AP, People'}
def font(s,z,b=True): s.c.select_font_face('Poppins',0,1 if b else 0);s.c.set_font_size(z)
P.font=font
SKN='#F0B184';SKD='#C97F58';HR='#4A2A22';TEE='#F5B82E';TED='#C98A12';INK='#2B1620'
NS=[(0,'#050A20'),(.3,'#0C1C48'),(.5,'#23477F'),(1,'#23477F')]
N2=[(0,'#03101C'),(.3,'#08283C'),(.5,'#1B5566'),(1,'#1B5566')]
DAY=[(0,'#1670BE'),(.3,'#56B4E3'),(.5,'#D9F2F2'),(1,'#D9F2F2')]
DUSK=[(0,'#2A1750'),(.24,'#8A3468'),(.4,'#F0714F'),(.5,'#FFC56B'),(1,'#FFC56B')]
SEA_N=('#2C5688','#061230','#9CC8F0');SEA_2=('#215E6C','#031420','#8FE0DC');SEA_D=('#6CC3D8','#0C5E8C','#FFFFFF');SEA_K=('#E58A5C','#2C1A4E','#FFD79A')
def limb(p,pts,f,w,hand=None):
    p.ln(pts,f,w)
    if hand: p.ci(*pts[-1],hand,f)
def eyes(p,mood,t,lx=0,ly=0,sq=1):
    bl=(t%2.9)<.1 and mood in('calm','worry','happy','tired','shy')
    for q in(-1,1):
        x=q*62
        if mood=='shut' or bl: p.arc(x,-6,30,math.pi*.15,math.pi*.85,INK,10)
        elif mood=='happy': p.arc(x,16,30,math.pi*1.12,math.pi*1.88,INK,11)
        elif mood=='strain': p.ln([(x+q*30,-24),(x-q*24,2),(x+q*30,26)],INK,12)
        else:
            r=54 if mood=='shock' else 46;p.ci(x,0,r,'#FFFFFF');p.ci(x+lx,4+ly,r*.52,'#3E7C86');p.ci(x+lx,4+ly,r*.28,'#10202A');p.ci(x+lx+9,-7+ly,r*.17,'#FFFFFF')
            if mood=='tired': p.c.save();p.c.new_path();p.c.arc(x,0,r+2,math.pi*1.0,math.pi*2);p.c.close_path();p.col(SKD);p.c.fill();p.c.restore()
        d={'shock':-16,'worry':-16,'strain':14,'tired':-10,'shy':-14}.get(mood,0);y=-76 if mood!='happy' else -62
        p.ln([(x-30*q,y+d),(x+30*q,y-d)],'#3A1F1A',15)
def mouth(p,mood,t):
    c=p.c
    if mood=='shock': p.el(0,106,36,44,'#6E1B2A');p.el(0,132,22,15,'#F07A82')
    elif mood=='strain': p.rr(-48,78,96,44,18,'#6E1B2A');p.rr(-41,84,82,32,9,'#FFFFFF');[p.ln([(k,85),(k,115)],'#CFCAD6',4) for k in(-20,0,20)]
    elif mood=='worry': p.arc(0,126,30,math.pi*1.15,math.pi*1.85,'#6E1B2A',11)
    elif mood=='tired': p.el(0,104,26,14,'#6E1B2A')
    elif mood=='happy': c.new_path();c.arc(0,76,48,0,math.pi);c.close_path();p.col('#6E1B2A');c.fill();p.rr(-34,76,68,15,5,'#FFFFFF')
    elif mood=='shy': p.ln([(-34,102),(-12,94),(12,102),(34,94)],'#6E1B2A',11)
    elif mood=='chew': k=10*math.sin(t*11);p.el(0,102,44+k*.5,20+k,'#6E1B2A');p.rr(-34,90-k*.3,68,12,5,'#FFFFFF')
    else: p.ln([(-22,100),(22,100)],'#6E1B2A',11)
def face(p,mood,t,lx=0,ly=0,wet=1,burn=0,shade='#0A1D4A',sa=.34,rim='#BFE0FF',side=1,drip=True,eye=None,mth=True):
    """head centred on 0,0, ~340 wide. side: where the light is (1 right)"""
    c=p.c;p.ci(-166,16,34,SKN);p.ci(166,16,34,SKN);p.ci(-166,18,16,SKD);p.ci(166,18,16,SKD)
    c.push_group();p.el(0,6,168,176,SKN)
    c.save();c.new_path();c.save();c.translate(0,6);c.scale(168,176);c.arc(0,0,1,0,7);c.restore();c.clip()
    if burn: p.el(0,6,168,176,'#F0503A',.2*burn);p.el(0,34,120,54,'#F0503A',.22*burn)
    p.el(-104,66,34,20,'#FF7F70',.55);p.el(104,66,34,20,'#FF7F70',.55)
    p.ln([(-7,42),(9,46)],SKD,14)
    eyes(p,eye or mood,t,lx,ly)
    if mth: mouth(p,mood,t)
    lin(p,-side*175,40,side*90,-20,[(0,shade,sa*1.45),(.45,shade,sa*.85),(.75,shade,sa*.2),(1,shade,0)]);c.paint();c.restore();c.pop_group_to_source();c.paint()
    # hair: wet fringe with strands, or dry waves
    c.save();c.new_path();c.arc(0,6,186,math.pi*1.02,math.pi*1.98);c.curve_to(150,-70,110,-96,70,-92);c.curve_to(30,-70,-10,-112,-60,-88);c.curve_to(-110,-96,-150,-70,-184,-4);c.close_path();p.col(HR);c.fill();c.restore()
    if wet:
        for x,h,k in((-96,52,-8),(-58,74,6),(-16,46,-4),(34,66,8),(82,48,10)): p.poly([(x-20,-98),(x+22,-98),(x+k,-98+h+4*math.sin(t*2+x))],HR)
        for j in range(5): a=-math.pi*.82+j*.33;p.arc(0,6,150-j%2*18,a,a+.17,'#7C5146',7)
    else:
        for j in range(7): p.ci(-132+j*44,-116-34*math.sin(math.pi*(j+.5)/7),42,HR)
        p.arc(-40,-120,46,math.pi*1.1,math.pi*1.7,'#7C5146',9)
    if rim: p.arc(0,6,178,(-.62 if side>0 else math.pi+.02),(-.02 if side>0 else math.pi+.62),rim,8)
    if wet and drip:
        for j,(x,o) in enumerate(((-120,.1),(128,.55),(60,.8),(-70,.35))): q=(t*.8+o)%1;y=-40+q*170;p.ci(x+6*math.sin(j),y,7*(1-q*.3),'#CFEFFF',.85*(1-q*.5));p.poly([(x+6*math.sin(j)-5,y-2),(x+6*math.sin(j)+5,y-2),(x+6*math.sin(j),y-18)],'#CFEFFF',.6*(1-q))
def wline(p,x,y,s,t,wl): return [(x+j*20*s,y+s*(wl+9*math.sin(j*.55+t*2.6)+7*math.sin(j*.23-t*1.7))) for j in range(-60,61)]
def waterclip(p,x,y,s,t,wl):
    q=wline(p,x,y,s,t,wl);c=p.c;c.new_path();c.move_to(q[0][0],y-2600*s);[c.line_to(*a) for a in q];c.line_to(q[-1][0],y-2600*s);c.close_path();c.clip();c.new_path()
def foam(p,x,y,s,t,wl,w=12,h='#DFF6FF',low='#F0B184'):
    q=wline(p,x,y,s,t,wl);m=q[60-w:61+w]
    for j in range(5): a=w*20*s*(.85-.13*j)+14*s*math.sin(t*3+j);p.ln([(x-a,y+s*(wl+30+j*27)),(x+a,y+s*(wl+30+j*27))],low,11*s,.34-.06*j)
    p.ln(m,h,9*s,.85);p.ln([(a,b+15*s) for a,b in m[3:-5]],h,4*s,.4)
def torso(p,f,side=1,shade='#0A1D4A',sa=.34,low=620):
    c=p.c;c.save();c.new_path();c.move_to(-206,low);c.line_to(-206,330);c.curve_to(-204,236,-120,222,-60,206);c.line_to(60,206);c.curve_to(120,222,204,236,206,330);c.line_to(206,low);c.close_path();p.col(f);c.fill_preserve();c.clip()
    lin(p,-side*206,0,side*120,0,[(0,shade,sa*1.35),(.5,shade,sa*.7),(1,shade,0)]);c.paint();c.restore()
def back(p,x,y,s,t,rim='#FFE08A',arms=False,wl=300):
    c=p.c;c.save();waterclip(p,x,y,s,t,wl);c.translate(x,y);c.rotate(.04*math.sin(t*2));c.scale(s,s)
    if arms:
        for q in(-1,1):
            a=t*5.6+(0 if q>0 else math.pi);h=math.sin(a);hx=q*(250-60*h);hy=250-330*max(-.2,h);p.ln([(q*170,290),(q*(300-10*h),250-130*max(0,h)),(hx,hy)],SKD,78);p.ci(hx,hy,46,SKD)
    p.rr(-52,110,104,140,30,mix(SKD,INK,.25));torso(p,SKD);p.ln([(0,300),(0,420)],mix(SKD,INK,.25),8);p.ci(-182,34,34,SKD);p.ci(182,34,34,SKD);p.el(0,4,176,184,HR);[p.ci(-118+k*59,-122-26*math.sin(math.pi*(k+.5)/5),58,HR) for k in range(5)];[p.arc(0,40+j*34,120,-1.9+j*.1,-1.3-j*.1,'#6A4036',8) for j in range(3)]
    p.arc(0,4,176,-1.25,-.2,rim,10);p.ln([(150,240),(196,290)],rim,9,.8);c.restore();foam(p,x,y,s,t,wl,low=SKD)
def man(p,x,y,s,mood,t,tee=True,arms='tread',shiver=0,tilt=0,marks=0,wl=320,headonly=False,**k):
    """swimmer from the chest up; a wave drawn afterwards hides the lower part"""
    c=p.c;c.save()
    if headonly: c.translate(x,y);c.scale(s,s);p.rr(-46,110,92,150,30,SKD);face(p,mood,t,**k);c.restore();return
    if wl: waterclip(p,x,y,s,t,wl)
    c.translate(x+(5*math.sin(t*46) if shiver else 0),y);c.rotate(tilt+.05*math.sin(t*1.6));c.scale(s,s);f=TEE if tee else SKN;d=TED if tee else SKD
    def arm(q,pts,w=74):
        if tee: limb(p,pts,SKN,w-8,44);mx=[(pts[0][0]+(pts[1][0]-pts[0][0])*.8,pts[0][1]+(pts[1][1]-pts[0][1])*.8)];p.ln([pts[0]]+mx,TEE,w+12)
        else: limb(p,pts,SKN,w,44)
    if arms=='tread':
        for q in(-1,1): a=math.sin(t*3.4+q*.8);arm(q,[(q*170,290),(q*(290+14*a),330+20*a),(q*(372+34*a),236+30*a)])
    elif arms=='up':
        for q in(-1,1): a=math.sin(t*9+q*.5);arm(q,[(q*170,280),(q*260,110),(q*(215+40*a),-130)])
    p.rr(-52,120,104,120,34,SKD);torso(p,f,k.get('side',1),k.get('shade','#0A1D4A'),k.get('sa',.34),620 if wl else 1300)
    if tee: p.arc(0,182,66,.3,math.pi-.3,TED,16)
    else: p.ln([(-96,262),(-26,284)],SKD,9);p.ln([(96,262),(26,284)],SKD,9)
    if marks:
        for (a,b,l) in((-130,262,50),(-60,232,40),(70,236,46),(140,300,40),(-20,300,40)):
            p.ln([(a,b),(a+l*.5,b+16),(a+l,b)],'#E8304A',11,marks)
    face(p,mood,t,**k)
    if marks: p.ln([(-120,92),(-96,108),(-72,96)],'#E8304A',9,marks)
    c.restore()
    if wl: foam(p,x,y,s,t,wl,low=f)
def body(p,x,y,s,t,clothed=True,kick=5.0,up=0,sil=None,arm=True):
    """whole figure under water, shoulders at 0,0"""
    c=p.c;c.save();c.translate(x,y);c.rotate(.07*math.sin(t*1.3));c.scale(s,s);sk=sil or mix(SKN,'#1E6A94',.38);te=sil or mix(TEE,'#1E6A94',.3);je=sil or ('#27406F' if clothed else sk);sh=sil or '#16233F'
    for q in(-1,1):
        a=math.sin(t*kick+(0 if q>0 else math.pi));hx,hy=q*58,330;kx,ky=q*78+54*a,hy+170-18*abs(a);fx,fy=q*64-58*a+40*a,ky+176-26*max(0,a)
        p.ln([(hx,hy),(kx,ky),(fx,fy)],je,88 if clothed else 66)
        if clothed: p.ln([(fx-6,fy+30),(fx+44,fy+40)],'#E8E4EE' if not sil else sil,46)
        else: p.ln([(fx,fy+6),(fx+40,fy+24)],sk,40)
    if arm:
        for q in(-1,1): a=math.sin(t*3.2+q);p.ln([(q*96,30),(q*(200+12*a),84+26*a),(q*(292+26*a),10+50*a)],sk,58);p.ci(q*(292+26*a),10+50*a,36,sk)
    p.rr(-112,-30,224,300,70,te if clothed else sk);p.rr(-104,240,208,118,44,je if clothed else (sil or '#1C2C5A'))
    if clothed and not sil: p.ln([(-70,120),(-20,150),(-56,200)],mix(TED,'#1E6A94',.3),9);p.ln([(74,90),(30,170)],mix(TED,'#1E6A94',.3),9)
    elif not sil: p.ln([(-60,70),(-8,86)],mix(SKD,'#1E6A94',.4),9);p.ln([(60,70),(8,86)],mix(SKD,'#1E6A94',.4),9)
    c.restore()
def ring(p,x,y,t,s=1,h='#CFEFFF',a=.5):
    for j in range(3):
        u=(t*.45+j/3)%1;p.c.save();p.c.translate(x,y);p.c.scale(1,.22);p.c.new_path();p.c.arc(0,0,(120+330*u)*s,0,7);p.c.set_line_width(12*s*(1-u)+2);p.col(h,a*(1-u));p.c.stroke();p.c.restore()
def icon(p,x,y,k,kind,x_):
    def d():
        p.ci(0,0,104,'#F4F8FF');p.ci(0,0,92,'#DCE8F8')
        if kind=='vest': p.rr(-48,-56,40,112,16,'#FF7A2E');p.rr(8,-56,40,112,16,'#FF7A2E');p.rr(-52,-6,104,18,5,'#2B3350');p.rr(-52,28,104,14,5,'#2B3350')
        elif kind=='phone': p.rr(-34,-62,68,124,14,'#232B48');p.rr(-26,-48,52,90,6,'#6FC7F2');p.ci(0,52,6,'#DCE8F8')
        else: p.poly([(-66,12),(66,12),(46,44),(-46,44)],'#FFFFFF');p.poly([(-66,12),(66,12),(60,24),(-60,24)],'#C9405A');p.rr(-40,-14,80,26,5,'#8FA6CC');p.rr(-24,-36,52,24,5,'#8FA6CC');p.rr(-4,-58,22,24,4,'#C9405A')
        if x_>0: r=70*min(1,x_);p.ln([(-r,-r),(r,r)],'#E8223F',20);p.ln([(r,-r),(r-2*r*min(1,x_),-r+2*r*min(1,x_))],'#E8223F',20)
    p.at(x,y,k,d)
def cruise(p,x,y,s,t,night=True,flip=False,sm=True):
    """generic white cruise ship, waterline at y"""
    c=p.c;c.save();c.translate(x,y);c.scale(-s if flip else s,s)
    w='#DDE6F7' if night else '#FFFFFF';sh='#8C9CC4' if night else '#C6D4E6';L='#FFD97A' if night else '#5C86AE'
    for i,(a,b,yy) in enumerate(((-330,250,-250),(-370,300,-204),(-400,340,-158),(-430,380,-112))):
        p.rr(a,yy,b-a,50,10,w if i%2==0 else mix(w,sh,.35))
        for j in range(int((b-a-50)/34)): p.rr(a+28+j*34,yy+14,19,20,4,L,1 if (i*7+j*3)%5 else .45)
    p.poly([(-470,-66),(500,-66),(450,0),(404,40),(-430,40)],w);p.poly([(-452,2),(446,2),(404,40),(-430,40)],'#1F3A72')
    for j in range(24): p.ci(-420+j*34,-36,7,L)
    p.poly([(-210,-250),(-90,-250),(-110,-346),(-190,-346)],'#1FA5A0');p.rr(-194,-330,80,20,4,'#FFFFFF');p.rr(130,-286,150,40,10,sh);p.ln([(200,-286),(200,-350)],sh,8);p.ci(200,-352,8,'#FF5A4E')
    if sm: [p.ci(-150-q*170-20*math.sin(t+q*6),-360-q*90,16+40*q,'#C8D2E8',.28*(1-q)) for q in((t*.3+k/5)%1 for k in range(5))]
    c.restore()
def tanker(p,x,y,s,t):
    c=p.c;c.save();c.translate(x,y);c.scale(s,s)
    p.poly([(-560,-70),(540,-70),(600,-96),(560,40),(-530,40)],'#0C1D2C');p.poly([(-560,-70),(540,-70),(600,-96),(596,-82),(540,-54),(-558,-54)],'#274559');p.poly([(-536,10),(569,10),(560,40),(-530,40)],'#5E2030')
    p.rr(-520,-250,190,184,8,'#31536A');p.rr(-500,-290,150,44,8,'#3D667F');p.rr(-470,-360,56,74,6,'#7E2C3A')
    for i in range(3): [p.rr(-505+j*34,-236+i*50,20,20,4,'#FFE08A') for j in range(5)]
    for k in range(5): p.rr(-260+k*150,-104,110,36,8,'#1D3A4D');p.ln([(-205+k*150,-104),(-205+k*150,-170)],'#31536A',8)
    for a,b in((-425,-372),(-205,-176),(95,-176),(395,-176),(590,-110)): glow(p,a,b,90,'#FFE9A8',.75+.15*math.sin(t*3+a));p.ci(a,b,9,'#FFFBE6')
    c.restore()
def heli(p,x,y,s,t,flip=False,tilt=.06,lamp=True):
    c=p.c;c.save();c.translate(x,y+6*math.sin(t*3));c.rotate((-tilt if flip else tilt));c.scale(-s if flip else s,s)
    O='#F2572B';D='#B3361A';WH='#F3F6FC'
    p.poly([(-90,-30),(-380,-58),(-384,-28),(-90,40)],O);p.poly([(-384,-30),(-430,-140),(-392,-140),(-340,-46)],O);p.poly([(-250,-44),(-210,-46),(-214,12),(-242,4)],WH)
    p.el(0,10,170,92,O);p.c.save();p.c.new_path();p.c.rectangle(-180,26,400,90);p.c.clip();p.el(0,10,170,92,D);p.c.restore()
    c.new_path();c.arc(70,4,82,-1.35,.35);c.line_to(70,26);c.close_path();p.col('#BFE9F6');c.fill();p.rr(-70,-40,70,62,12,'#23314E');p.rr(-62,-32,54,40,8,'#FFE2A0')
    p.rr(-90,-96,130,30,12,D);p.rr(-22,-126,16,40,4,'#2B3350');p.ln([(-90,120),(100,120)],'#2B3350',12);p.ln([(-50,90),(-60,120)],'#2B3350',9);p.ln([(56,90),(66,120)],'#2B3350',9)
    k=abs(math.sin(t*31));p.el(-14,-128,330,15,'#DCE8F8',.34);p.ln([(-14-320*k,-128),(-14+320*k,-128)],'#E9F0FA',9,.8);p.ci(-412,-90,52,'#DCE8F8',.28);a=t*40;p.ln([(-412-46*math.cos(a),-90-46*math.sin(a)),(-412+46*math.cos(a),-90+46*math.sin(a))],'#E9F0FA',7,.8)
    p.ci(-430,-142,9,'#FF3B3B' if int(t*3)%2 else '#7A1414');p.ci(110,86,14,'#FFF7D6')
    c.restore()
def cone(p,x,y,x2,y2,w,a=.42,h='#FFF4C6'):
    c=p.c;c.new_path();c.move_to(x-8,y);c.line_to(x+8,y);c.line_to(x2+w,y2);c.line_to(x2-w,y2);c.close_path();lin(p,x,y,x2,y2,[(0,h,a),(1,h,a*.28)]);c.fill();p.el(x2,y2,w,w*.2,h,a*.55)
def jelly(p,x,y,s,t,ph=0,h='#F58BD0'):
    c=p.c;u=math.sin(t*3+ph);c.save();c.translate(x,y+18*u);c.rotate(.12*math.sin(t+ph));c.scale(s,s);glow(p,0,10,190,h,.32)
    for j in range(6):
        k=-64+j*26;p.ln([(k+14*math.sin(t*3.2+j+ph+i*.55)*(i/7),20+i*36) for i in range(8)],h if j%2 else '#FFD3EE',7 if j%2 else 12,.65)
    c.new_path();c.save();c.scale(1+.08*u,1-.1*u);c.arc(0,10,96,math.pi,0);c.restore()
    for j in range(5): c.curve_to(84-j*38,44,66-j*38,44,58-j*38.5,12)
    c.close_path();lin(p,0,-90,0,40,[(0,'#FFE3F5',.92),(1,h,.75)]);c.fill();p.el(-34,-42,22,13,'#FFFFFF',.7);c.restore()
def beast(p,x,y,s,t,rot=0):
    """unknown grey fish with a flat mouth"""
    c=p.c;c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=20*math.sin(t*9)
    p.poly([(250,0),(400,-96+w),(360,0+w),(400,88+w)],'#3C566E');p.poly([(0,-80),(110,-214),(130,-66)],'#3C566E');p.poly([(-10,60),(70,170),(90,50)],'#34495F')
    c.new_path();c.move_to(-300,-64);c.curve_to(-240,-124,80,-130,290,0);c.curve_to(90,112,-220,122,-312,66);c.curve_to(-330,30,-326,-30,-300,-64);c.close_path();lin(p,0,-110,0,100,[(0,'#4D6C87',1),(.55,'#6F91AB',1),(1,'#C9DCE6',1)]);c.fill()
    p.ln([(-312,34),(-196,34)],'#22323F',16);p.ln([(-300,50),(-204,50)],'#DCE8EE',7);p.ci(-196,-30,19,'#FFFFFF');p.ci(-201,-28,10,'#101820');p.arc(-120,0,64,-.9,.9,'#3C566E',8)
    c.restore()
def fin(p,x,y,s,t,f='#22384F'):
    c=p.c;c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-90,20);c.curve_to(-50,-90,10,-170,92,-196);c.curve_to(62,-120,76,-50,104,20);c.close_path();lin(p,-60,-100,90,0,[(0,mix(f,'#9CC8F0',.45),1),(1,f,1)]);c.fill()
    for q in(-1,1): p.ln([(q*60,16),(q*190,50),(q*330,104)],'#DDF3FF',13,.65)
    p.el(0,20,120,15,'#DDF3FF',.8);c.restore()
def kin(p,x,y,s,sk,hr,top,mood,t,long=False):
    c=p.c;c.save();c.translate(x,y+7*math.sin(t*6+x));c.scale(s,s)
    if long: p.rr(-176,-60,352,300,120,hr)
    p.rr(-196,216,392,700,120,top);p.rr(-44,130,88,110,30,sk);p.el(0,4,150,158,sk);c.save();c.new_path();c.arc(0,0,170,math.pi,0);c.close_path();c.clip();p.el(0,-14,158,152,hr);c.restore();p.el(0,26,136,86,sk)
    c.scale(.9,.9);eyes(p,mood,t);mouth(p,mood,t);c.restore()
def rescuer(p,x,y,s,t,mood='calm',thumb=0,lx=0):
    c=p.c;c.save();waterclip(p,x,y,s,t,330);c.translate(x,y);c.rotate(.04*math.sin(t*1.5+1));c.scale(s,s);S2='#A9694A'
    if thumb>0: q=ez(thumb);X=282;Y=420-300*q;p.ln([(180,340),(300,400),(X,Y+40)],'#F2572B',86);p.rr(X-62,Y-50,124,112,34,'#22304F');p.ln([(X-34,Y-30),(X-40,Y-84)],'#22304F',50);[p.ln([(X-8,Y-22+j*26),(X+46,Y-22+j*26)],'#3F5484',7) for j in range(3)]
    p.rr(-52,120,104,140,30,'#22304F');torso(p,'#F2572B',1,'#3A0A1A',.3);p.rr(-130,236,70,240,18,'#22304F');p.rr(60,236,70,240,18,'#22304F');p.rr(-30,300,60,26,6,'#FFE14D')
    p.el(0,6,162,170,S2);p.el(-100,66,30,18,'#D9705A',.5);p.el(100,66,30,18,'#D9705A',.5);p.ln([(-7,42),(9,46)],'#7E4A33',14);eyes(p,mood,t,lx);mouth(p,mood,t)
    c.save();c.new_path();c.arc(0,-6,188,math.pi*1.0,math.pi*2);c.line_to(176,20);c.line_to(146,20);c.curve_to(140,-96,-140,-96,-146,20);c.line_to(-176,20);c.close_path();p.col('#FFD23F');c.fill();c.restore()
    p.rr(-150,-132,300,72,34,'#17233D');p.rr(-132,-120,264,48,22,'#8ADCF0');p.poly([(-90,-118),(-50,-118),(-84,-74),(-118,-74)],'#FFFFFF',.5);p.arc(0,-6,180,-1.1,-.35,'#FFF2B8',9);p.ln([(-166,10),(-120,142),(0,186),(120,142),(166,10)],'#17233D',11);c.restore();foam(p,x,y,s,t,330,low='#F2572B')
def clock(p,x,y,k,hh,mm,lab):
    def d():
        p.ci(0,0,126,'#101A38');p.ci(0,0,110,'#FFFDF4')
        for j in range(12): a=j*math.pi/6;p.ln([(92*math.sin(a),-92*math.cos(a)),(102*math.sin(a),-102*math.cos(a))],'#101A38',6)
        a=(hh%12+mm/60)*math.pi/6;p.ln([(0,0),(54*math.sin(a),-54*math.cos(a))],'#101A38',14);a=mm*math.pi/30;p.ln([(0,0),(82*math.sin(a),-82*math.cos(a))],'#E8304A',9);p.ci(0,0,12,'#101A38')
        p.rr(-120,140,240,74,26,'#101A38',.92);p.tx(lab,0,177,46,'#FFD60A',mw=210)
    p.at(x,y,k,d)
def nightbase(p,t,pal=NS,mx=800,my=640,st=1):
    sky(p,pal);stars(p,t,110,820,a=st);moon(p,mx,my,58);cloudband(p,720,t,mix(pal[2][1],'#000820',.3),.55,10,3)
def scene(p,id,t,d,l):
    c=p.c
    if id=='hook':
        i,u,n=cut(t,d,(.53,));q=u/n
        if i==0:
            cam(c,q,(1.10,0,30),(1.28,0,-10),t);nightbase(p,t,mx=850,my=640)
            m='shut' if u<.3 else 'shock';up=130*(1-ez(max(0,u-.12)/.4))
            sea(p,800,t,*SEA_N,between={3:lambda r:glitter(p,850,830,1500,t,'#FFF0C4',.6,20,300),4:lambda r:(ring(p,540,1290,t,1.5),man(p,540,985+up+14*math.sin(t*1.9),1.35,m,t,lx=10*math.sin(t*5)))},A=34);splash(p,540,1250,u-.15,1.5,n=26)
        else:
            cam(c,q,(1.9,0,-150),(1.06,0,0),t);nightbase(p,t,mx=760,my=600)
            sea(p,800,t,*SEA_N,n=8,between={3:lambda r:glitter(p,760,815,1700,t,'#FFF0C4',.6,20,330),4:lambda r:(ring(p,500,1120,t,.35),man(p,500,r(500)-46,.24,'shock',t,lx=12*math.sin(t*3),drip=False))},A=30)
        vignette(p,.7)
    elif id=='strip':
        i,u,n=cut(t,d,(.5,.74));q=u/n
        if i==0:
            cam(c,q,(1.08,0,0),(1.2,0,-30),t);nightbase(p,t,mx=390,my=560)
            sea(p,860,t,*SEA_N,between={3:lambda r:glitter(p,390,880,1500,t,'#FFF0C4',.5,20,260),5:lambda r:(ring(p,540,1400,t,1.1),man(p,540,1150+12*math.sin(t*1.9),.92,'worry',t,lx=-22 if u<.75 else 0 if u<1.4 else 22,side=-1))},A=30)
            for j,(k,x) in enumerate((('vest',240),('phone',540),('ship',840))): a=.05+j*.68;icon(p,x,690-(40 if j==1 else 0),pop((u-a)/.3),k,(u-a-.28)/.2)
        elif i==1:
            cam(c,q,(1.06,0,30),(1.14,0,-60),t,.02);under(p,t,surf=640);dy=90*ez(q);surface(p,t,640)
            man(p,540,545+dy,.68,'strain',t,headonly=True);surface_over(p,t,640);body(p,540,760+dy,1.0,t,True,4.5);bubbles(p,540,1250,t,16,190,560)
            for x in(300,780): a=ez((u*1.6+(.2 if x>500 else 0))%1);p.ln([(x,980+a*120),(x,1120+a*120)],'#9FE3FF',16,.7*(1-a));p.poly([(x-34,1110+a*120),(x+34,1110+a*120),(x,1170+a*120)],'#9FE3FF',.7*(1-a))
        else:
            cam(c,q,(1.08,0,40),(1.14,0,10),t,.02);under(p,t,surf=560);surface(p,t,560);man(p,690,566,.38,'strain',t,headonly=True,drip=False);surface_over(p,t,560);body(p,690,680,.55,t,False,6)
            def piece(x,y,r,fn): c.save();c.translate(x,y);c.rotate(r);fn();c.restore()
            def tee(): te=mix(TEE,'#1E6A94',.25);p.poly([(-120,-120),(-50,-140),(50,-140),(120,-120),(200,-20),(130,40),(108,0),(112,170),(-112,170),(-108,0),(-130,40),(-200,-20)],te);p.arc(0,-140,46,.1,math.pi-.1,'#0B3358',20);p.ln([(-60,40),(-30,120)],mix(TED,'#1E6A94',.3),10);p.ln([(60,10),(40,110)],mix(TED,'#1E6A94',.3),10)
            def jeans(): p.poly([(-90,-170),(90,-170),(120,180),(30,180),(0,-40),(-30,180),(-120,180)],'#31508A');p.rr(-92,-178,184,32,8,'#22386A')
            def shoe(): p.rr(-80,-30,160,60,26,'#EFEAF4');p.rr(-80,14,160,22,10,'#C9405A')
            bubbles(p,430,1250,t,12,160,500,5)
            piece(380+20*math.sin(t*2),820+230*q,.25*math.sin(t*1.6),tee);piece(720+20*math.sin(t*1.7),1060+230*q,.5+.2*math.sin(t*1.3),lambda:(c.scale(.85,.85),jeans()));piece(300,1230+190*q,-.6+.9*q,shoe);piece(820,800+300*q,.7-.8*q,lambda:(c.scale(.8,.8),shoe()))
        vignette(p,.66)
    elif id=='sink':
        i,u,n=cut(t,d,(.5,));q=u/n
        if i==0:
            cam(c,q,(1.12,0,0),(1.24,0,0),t,.02);under(p,t,surf=820,top='#15587D',mid='#08294A');surface(p,t,820)
            moon(p,840,560,46);dy=190*math.sin(min(1,q*1.15)*math.pi)**1.4
            body(p,540,960+dy,1.0,t,False,2 if q<.5 else 11);bubbles(p,540,900+dy,t,18,120,420,3);man(p,540,735+dy,.72,'strain' if dy>70 else 'shock',t,headonly=True,drip=False)
            surface_over(p,t,820)
        else:
            cam(c,q,(1.5,0,120),(1.06,0,0),t,.02);lin(p,0,300,0,H,[(0,'#2A86AE',1),(.25,'#0E4470',1),(.6,'#041630',1),(1,'#00030A',1)]);c.paint();glow(p,600,420,620,'#CFF4FF',.5)
            for k in range(6): a=k*.35-.9;c.new_path();c.move_to(600,380);c.line_to(600+1300*math.sin(a-.05),380+1300*math.cos(a));c.line_to(600+1300*math.sin(a+.05),380+1300*math.cos(a));c.close_path();lin(p,0,400,0,1400,[(0,'#CFF4FF',.16),(1,'#CFF4FF',0)]);c.fill()
            body(p,560,640,.36,t,False,8,sil='#06182E');p.ci(560,598,54,'#06182E');bubbles(p,560,900,t,9,60,260,4,s=.6)
            for k in range(3): p.el(300+240*k,1500+60*k,420,110,'#00030A',.5)
        vignette(p,.7)
    elif id=='back':
        i,u,n=cut(t,d,(.24,.42,.68));q=u/n
        if i==0:
            cam(c,q,(1.06,60,0),(1.14,-60,0),t,.004);sky(p,[(0,'#1A1146'),(.3,'#4B2A78'),(.5,'#C25B7C'),(1,'#C25B7C')]);stars(p,t,70,700);cloudband(p,760,t,'#7A3E80',.6,14,5)
            sea(p,900,t,'#8A4A7E','#17123E','#FFC9B8',between={1:lambda r:(cruise(p,520+50*q,960,1.02,t),glitter(p,520,1010,1260,t,'#FFD97A',.6,500,760,18))},A=20)
        elif i==1:
            cam(c,q,(1.06,0,0),(1.16,0,-20),t,.006);sky(p,[(0,'#241452'),(.35,'#5B2E78'),(1,'#A04A6E')]);stars(p,t,50,600)
            for k in range(2):
                pts=[(-80+x*62,520+k*90+70*math.sin(math.pi*((x%7)/7))) for x in range(21)];p.ln(pts,'#2A1748',5);[(glow(p,a,b+12,60,cc,.6),p.ci(a,b+12,12,cc)) for (a,b),cc in zip(pts[::1],['#FFD97A','#FF8FA0','#8CF0D0']*7)]
            p.rr(-200,1380,1500,700,0,'#3B1E4A');[p.rr(-200+a*190,1380,12,600,0,'#552C62') for a in range(8)]
            kin(p,190,1010,.78,'#F2BE94','#6B3A24','#E8577E','happy',t,True);kin(p,900,990,.82,'#F0B184','#9A9AAE','#2FA8A0','happy',t);kin(p,80,1180,.7,'#EDB287','#3A241E','#5C7BE0','happy',t+1);kin(p,1010,1190,.7,'#F0B184','#C2703A','#F08A3C','happy',t+2,True)
            c.save();c.translate(540,1060+16*abs(math.sin(t*6)));c.rotate(.08*math.sin(t*6));man(p,0,0,1.0,'happy',t,arms=None,wl=None,wet=0,shade='#4A1E5A',sa=.2,rim='#FFD97A')
            a=math.sin(t*16);p.ln([(-170,300),(-250,400),(-90+20*a,430+30*a)],SKN,64);p.ci(-90+20*a,430+30*a,44,SKN);p.ln([(170,300),(300,330),(330,200)],SKN,64);p.ci(330,200,44,SKN)
            for s_ in(-1,1): p.ln([(s_*168,290),(s_*220,352 if s_<0 else 306)],TEE,86)
            c.restore()
            for k in range(4): z=(t*.7+k/4)%1;X=250+k*190+30*math.sin(t*3+k);Y=880-z*260;p.at(X,Y,.9,lambda:(p.ci(0,0,20,'#FFD97A',1-z),p.ln([(18,0),(18,-70),(46,-54)],'#FFD97A',8,1-z)))
        elif i==2:
            cam(c,q,(1.08,0,0),(1.22,0,-30),t,.004);lin(p,0,300,0,H,[(0,'#37204E',1),(1,'#6B3550',1)]);c.paint()
            p.poly([(-200,-200),(300,560),(300,1240),(-200,2100)],'#4E2C5E');p.poly([(1280,-200),(780,560),(780,1240),(1280,2100)],'#45264F');p.poly([(300,1240),(780,1240),(1300,2100),(-220,2100)],'#7C2F45');p.poly([(420,1240),(660,1240),(900,2100),(180,2100)],'#A4455A');p.rr(300,560,480,680,0,'#5B3468')
            for k in range(3): z=.5+k*.5;glow(p,300-180*k,720-90*k,150*z,'#FFD08A',.55);glow(p,780+180*k,720-90*k,150*z,'#FFD08A',.55);p.rr(288-180*k,690-90*k,24*z,60*z,8,'#FFE9B8');p.rr(768+180*k,690-90*k,24*z,60*z,8,'#FFE9B8')
            p.rr(420,700,240,540,12,'#2B1838');p.rr(436,716,208,524,8,'#8E5A6E');p.ci(616,990,12,'#FFD97A');p.rr(424,612,232,70,14,'#F4F8FF');p.tx('RESTROOM',540,647,36,'#2B1838',mw=200)
            z=1-.42*ez(q*1.05);X,Y=540,1250-60*(1-z)+10*abs(math.sin(t*8))
            c.save();c.translate(X,Y-130);c.scale(z*.82,z*.82);a=math.sin(t*8);p.el(0,640,200,30,'#1A0E26',.4);[p.ln([(k*56,330),(k*60,600+24*a*k)],'#27406F',92) for k in(-1,1)];[p.ln([(k*124,110),(k*168,240),(k*150,330+22*a*k)],SKN,56) for k in(-1,1)];p.rr(-134,50,268,320,80,TEE);p.rr(-40,0,80,80,26,SKD);p.ci(-118,-100,26,SKN);p.ci(118,-100,26,SKN);p.ci(0,-120,124,HR);[p.ci(-90+k*45,-190-14*math.sin(k),40,HR) for k in range(5)];c.restore()
            clock(p,250,650,pop((u-.15)/.35),11,0,'11 PM')
        else:
            cam(c,q,(1.1,0,40),(1.3,0,-60),t,.012);nightbase(p,t,mx=180,my=620);k=ez(q)
            def shipwall(r): cruise(p,690+220*k,1010-60*k,1.5-.75*k,t,sm=False)
            sea(p,900,t,*SEA_N,between={1:shipwall,4:lambda r:(ring(p,330,1290,t,.6),splash(p,330,1280,(u-.25)/.8,1.25,n=30))},A=26)
            if u<.3: c.save();c.translate(330,720+1800*u*u+220*u);c.rotate(3*u);body(p,0,0,.3,t,True,9,sil='#04091C');p.ci(0,-46,38,'#04091C');c.restore()
            b=ss(.55,.95,q)*.96;p.c.identity_matrix();c.set_source_rgba(0,0,0,b);c.paint()
            if b>.25: p.tx('?',540,930,420,'#FFFFFF',a=(b-.25))
        vignette(p,.55)
    elif id=='jelly':
        i,u,n=cut(t,d,(.48,));q=u/n
        if i==0:
            cam(c,q,(1.06,0,40),(1.13,0,55),t,.02);under(p,t,'#3A4FA0','#1C1F62','#070722',640,'#D8C8FF',.2);surface(p,t,640,'#E0D4FF','#141238','#5A62B8');man(p,540,560,.68,'worry',t,headonly=True,ly=14,drip=False);surface_over(p,t,640);body(p,540,770,1.0,t,False,6)
            for k,(x,y,s_) in enumerate(((170,1350,1.0),(900,1280,1.1),(400,1520,1.25),(760,1560,.9),(120,960,.6),(960,900,.62),(560,1700,1.1))): jelly(p,x+40*math.sin(t+k),y-320*ez(q)*(.6+.1*k),s_,t,k*1.3,['#F58BD0','#B98CFF','#8CC8FF'][k%3])
        else:
            cam(c,q,(1.16,0,10),(1.3,0,-20),t,.018);nightbase(p,t,[(0,'#120C34'),(.3,'#2A2266'),(.5,'#6A5AA8'),(1,'#6A5AA8')],170,630);z=int(u*3.2)
            sea(p,820,t,'#5E58A8','#0E0C34','#E0D4FF',between={4:lambda r:man(p,540+10*math.sin(t*40)*(1 if (u*3.2)%1<.35 else 0),1010,1.2,'strain',t,tee=False,marks=min(1,.3+u))},A=30)
            for k,(x,y) in enumerate(((200,1330),(860,1350),(520,1420),(1000,1230),(70,1210))): glow(p,x,y,170,'#F58BD0',.5+.2*math.sin(t*5+k));p.el(x,y,80,34,'#FFC6EA',.5)
            for k,(x,y) in enumerate(((270,1180),(810,1190),(420,1250))):
                if z%3==k or u*3.2>3: p.ln([(x,y-60),(x+26,y-18),(x-16,y+4),(x+16,y+52)],'#FFF27A',12)
        vignette(p,.62)
    elif id=='fin':
        i,u,n=cut(t,d,(.5,.78));q=u/n;pal=[(0,'#0A1A34'),(.3,'#1D4562'),(.5,'#7FA6A8'),(1,'#7FA6A8')];sc=('#6A97A0','#0A2436','#E4FBFF')
        if i==0:
            cam(c,q,(1.06,0,0),(1.2,0,-60),t,.016);sky(p,pal);cloudband(p,620,t,'#3C6478',.6,16,2);cloudband(p,740,t,'#5C8690',.6,22,6);z=ez(q)*.5+q*q*.5
            sea(p,840,t,*sc,between={1+int(z*3.4):lambda r:fin(p,620-80*z+30*math.sin(t*3),960+300*z,.34+1.25*z,t),5:lambda r:None},A=28)
            back(p,270,1330,.95,t,'#B8DDE2')
            wave(p,1660,t,26,220,1,2,'#0E3044','#051420','#E4FBFF',.4)
        elif i==1:
            cam(c,q,(1.06,0,50),(1.13,0,70),t,.02);under(p,t,'#2D7C92','#0C3C52','#03141E',640,'#D8FFFA');surface(p,t,640,'#D8FFFA','#1D4562','#8FBCC0');man(p,350,550,.68,'shock' if q<.42 else 'strain',t,headonly=True,lx=16,ly=12,drip=False);surface_over(p,t,640);hit=.42
            kx=ez(q/hit) if q<hit else 1;X=1260-540*kx+(0 if q<hit else 560*(q-hit)/(1-hit));body(p,350,760,1.0,t,False,3)
            p.ln([(410,1090),(540,1180),(540+150*ss(hit-.15,hit,q)-60*ss(hit,1,q),1190)],mix(SKN,'#1E6A94',.38),72);beast(p,X,1200,.95 if q<hit else .95,t,0) if q<hit else (c.save(),c.translate(2*X,0),c.scale(-1,1),beast(p,X,1200,.95,t,0),c.restore())
            if q>hit: k=pop((q-hit)/.12);[p.ln([(700+90*math.cos(a),1190+90*math.sin(a)),(700+(150+60*k)*math.cos(a),1190+(150+60*k)*math.sin(a))],'#FFF27A',14,max(0,1-(q-hit)*1.8)) for a in [j*math.pi/5 for j in range(10)]]
            bubbles(p,640,1250,t,20,260,560,6)
        else:
            cam(c,q,(1.2,0,0),(1.1,0,0),t,.016);sky(p,pal);cloudband(p,620,t,'#3C6478',.6,16,2);z=ez(q)
            sea(p,840,t,*sc,between={2:lambda r:fin(p,700+160*z,960-30*z,.42-.28*z,t) if z<.85 else ring(p,860,930,t,.2),5:lambda r:man(p,400,1140,.95,'shock',t,tee=False,lx=24,shade='#123244')},A=28)
        vignette(p,.6)
    elif id=='noon':
        i,u,n=cut(t,d,(.17,.41,.69));q=u/n
        if i==0:
            cam(c,q,(1.1,0,0),(1.2,0,0),t,.01);sky(p,DAY);glow(p,540,640,900,'#FFFBE0',.9);sea(p,900,t,*SEA_D,A=22);clock(p,540,780,1.7*pop((u+.2)/.35),12,0,'NOON')
        elif i==1:
            cam(c,q,(1.06,0,0),(1.16,0,-10),t,.004);lin(p,0,300,0,H,[(0,'#CDE3E6',1),(1,'#8FB6C2',1)]);c.paint();p.ci(540,700,170,'#F4F8FF');p.ci(540,700,140,'#56B4E3');c.save();c.new_path();c.arc(540,700,140,0,7);c.clip();wave(p,720,t,8,60,1,0,'#2C88B8','#0C5E8C','#FFFFFF',.5);c.restore()
            p.rr(120,1010,840,90,40,'#B98A6A');p.rr(90,1080,900,420,40,'#F4F8FF');p.rr(90,1200,900,300,30,'#4A9CB8');p.rr(150,1050,330,120,50,'#FFFFFF');p.rr(600,1050,330,120,50,'#FFFFFF');p.ln([(200,1120),(420,1120)],'#D5DFEA',6);p.ln([(650,1120),(870,1120)],'#D5DFEA',6)
            kin(p,210,1230,.9,'#F2BE94','#6B3A24','#E8577E','shock',t*.3,True);kin(p,880,1240,.88,'#F0B184','#9A9AAE','#2FA8A0','worry',t*.3)
            p.at(540,1180,pop((u-.2)/.3),lambda:(p.ci(0,0,86,'#FFD60A'),p.tx('?',0,0,120,'#2B1620')))
        elif i==2:
            cam(c,q,(1.2,0,0),(1.06,0,0),t,.004);lin(p,0,300,0,H,[(0,'#1C86B4',1),(1,'#0C5E8C',1)]);c.paint();r=random.Random(3)
            for k in range(60): x=r.uniform(-150,1230);y=r.uniform(300,1950);p.arc(x,y,26,math.pi*1.2,math.pi*1.8,'#7FD0E8',5) if math.sin(t*2+k)>-.3 else None
            def path(z):  # up the right side, U-turn, back down
                if z<.35: return 740,1250-1400*z*.35,-math.pi/2
                if z<.65: a=(z-.35)/.3*math.pi;return 540+200*math.cos(a),1078-200*math.sin(a),-math.pi/2-a
                return 340,1078+(z-.65)*1100,math.pi/2
            z=.12+.78*q;pts=[path(j/60)[:2] for j in range(61)]
            c.new_path();[c.line_to(*a) for j,a in enumerate(pts) if j/60<=z];c.set_dash([30,34]);c.set_line_width(12);c.set_line_cap(1);p.col('#FFFFFF',.85);c.stroke();c.set_dash([])
            x,y,a=path(z);c.save();c.translate(x,y);c.rotate(a);p.ln([(-150,-60),(-60,0),(-150,60)],'#FFFFFF',10,.5);p.poly([(-110,-44),(60,-44),(130,0),(60,44),(-110,44)],'#FFFFFF');p.rr(-90,-28,130,56,10,'#C6D4E6');p.rr(-60,-16,40,32,6,'#1FA5A0');c.restore()
        else:
            s0=1.9-.9*ez(q);c.translate(540,1000);c.scale(s0,s0);c.translate(-540,-1000);lin(p,0,300,0,H,[(0,'#2C9CC4',1),(1,'#0B5684',1)]);c.paint();r=random.Random(5)
            for k in range(190): x=r.uniform(-100,1180);y=r.uniform(-50,2000);w=r.uniform(14,46);p.arc(x,y,w*.6,math.pi*1.2,math.pi*1.8,'#8FDDF0',4 if k%3 else 6) if math.sin(t*2.3+k*1.7)>-.5 else None
            p.ci(540,1000,12,SKN);p.ci(540,996,9,HR);[p.ln([(540+b*9,1002),(540+b*20,998+6*math.sin(t*9+b))],SKN,6) for b in(-1,1)];k=(t*.8)%1;p.arc(540,1000,24+60*k,0,7,'#FFFFFF',5*(1-k)+.5)
        vignette(p,.42,h='#04263C')
    elif id=='stick':
        i,u,n=cut(t,d,(.45,));q=u/n;hot=[(0,'#1F86C6'),(.28,'#8FD0E0'),(.45,'#FFF0C0'),(1,'#FFF0C0')]
        sky(p,hot)
        if i==0:
            cam(c,q,(1.06,0,0),(1.16,0,-20),t,.014);sky(p,hot);glow(p,800,560,620,'#FFF8D0',.95);p.ci(800,560,74,'#FFFDF0')
            sea(p,840,t,*SEA_D,between={3:lambda r:glitter(p,800,860,1500,t,'#FFFFFF',.9,40,420,36),5:lambda r:(ring(p,420,1400,t,1),man(p,400,1130,.98,'tired',t,tee=False,burn=1,lx=26,ly=14,shade='#2A6A8E',sa=.22,rim='#FFF3C0'),
              (c.save(),c.translate(1020-230*ez(q),1400+10*math.sin(t*2)),c.rotate(-.14+.06*math.sin(t*2)),bamboo(p),c.restore()))},A=24)
        else:
            cam(c,q,(1.16,0,0),(1.28,0,-10),t,.014);sky(p,hot);glow(p,860,520,620,'#FFF8D0',.95)
            sea(p,860,t,*SEA_D,between={4:lambda r:(man(p,540,960,1.4,'chew',t,tee=False,arms=None,burn=1,eye='tired',ly=10,shade='#2A6A8E',sa=.22,rim='#FFF3C0'),
              (c.save(),c.translate(690,1112+6*math.sin(t*11)),c.rotate(-.12),c.scale(.95,.95),bamboo(p),c.restore(),p.ln([(960,1500),(900,1290),(850,1130)],SKN,100),p.ci(846,1110,62,SKN),p.ln([(800,1092),(792,1140)],SKD,10),p.ln([(826,1086),(820,1146)],SKD,10)))},A=26)
        vignette(p,.35,h='#3A2A10')
    elif id=='lights':
        i,u,n=cut(t,d,(.36,.62));q=u/n
        if i==0:
            cam(c,q,(1.16,0,0),(1.05,0,0),t,.01);sky(p,DUSK);y=700+190*q;glow(p,540,y,700,'#FFE08A',.8);p.ci(540,y,110,'#FFE9A8');cloudband(p,620,t,'#B04A6A',.6,14,2);cloudband(p,760,t,'#E0705A',.55,20,8)
            sea(p,860,t,*SEA_K,between={3:lambda r:glitter(p,540,880,1750,t,'#FFE9A8',.85,60,360,34),4:lambda r:(ring(p,540,1130,t,.4,'#FFD79A'),sil(p,540,r(540)-36,.27,'#1B0E30',t))},A=26)
        elif i==1:
            cam(c,q,(1.2,0,0),(1.3,0,0),t,.014);nightbase(p,t,N2,170,630)
            sea(p,840,t,*SEA_2,between={4:lambda r:man(p,540,1000,1.3,'strain',t,tee=False,arms=None,shiver=1,eye='worry',burn=.4,shade='#04222E',sa=.4,rim='#A8F0EA')},A=30)
            z=(t*1.4)%1;p.el(600+70*z,1090-40*z,50+70*z,24+36*z,'#DDF6F6',.32*(1-z))
        else:
            cam(c,q,(1.05,0,0),(1.22,-40,-20),t,.014);nightbase(p,t,N2,200,620);k=pop((u-.15)/.4)
            sea(p,850,t,*SEA_2,between={0:lambda r:(tanker(p,690,868,.3,t),glow(p,690,830,330,'#FFE9A8',.55*min(1,k)),glitter(p,690,880,1300,t,'#FFE08A',.8,120,260,20)),5:lambda r:back(p,350,1230,.9,t)},A=28)
        vignette(p,.62)
    elif id=='swim':
        i,u,n=cut(t,d,(.5,));q=u/n
        if i==0:
            cam(c,q,(1.1,40,0),(1.18,-40,-20),t,.016);nightbase(p,t,N2,160,620)
            sea(p,850,t*1.3,*SEA_2,between={1:lambda r:(tanker(p,800-60*q,910,.48+.05*q,t),glitter(p,800,930,1300,t,'#FFE08A',.8,160,320,20)),5:lambda r:back(p,520,1180,.95,t,arms=True,wl=280)},A=34);k=(t*5.6/6.283+.45)%1;splash(p,760,1400,k,1.1,seed=int(t));splash(p,280,1400,(k+.5)%1,1.1,seed=int(t)+9)
        else:
            cam(c,q,(1.06,0,0),(1.16,0,-10),t,.018);nightbase(p,t,N2,170,600)
            def wv(r):
                a=math.sin(t*10);man(p,540,1120,.98,'shock',t,tee=False,arms='up',shade='#04222E',sa=.36,rim='#FFE08A')
                for s_,f in((-1,'#F4F0FA'),(1,'#F4F0FA')):
                    g=math.sin(t*9+s_*.5);hx,hy=540+s_*(215+40*g)*.98,1120-130*.98;g2=math.sin(t*9+s_*.5-.9);c.save();c.translate(hx,hy);c.rotate(-.75*g2*1.0);p.ln([(0,10),(0,-120),(s_*64,-150)],f,58);p.ln([(-27,-14),(27,-14)],'#E8304A',12);p.ln([(-27,-38),(27,-38)],'#E8304A',12);c.restore()
            sea(p,850,t,*SEA_2,between={1:lambda r:(tanker(p,560,940,.82+.06*q,t),glitter(p,560,970,1300,t,'#FFE08A',.8,500,600,22)),5:wv},A=34)
        vignette(p,.6)
    elif id=='heli':
        i,u,n=cut(t,d,(.32,.7));q=u/n
        if i==0:
            cam(c,q,(1.06,0,20),(1.14,0,0),t,.008);nightbase(p,t,N2,900,560);X=-160+680*ez(q);hy=690
            sea(p,960,t,*SEA_2,between={1:lambda r:tanker(p,600,1040,.8,t),4:lambda r:None},A=26);cone(p,X+80,hy+70,X+170+50*math.sin(t*2),1180,120);heli(p,X,hy,.8,t)
        elif i==1:
            cam(c,q,(1.05,0,0),(1.14,0,0),t,.004);lin(p,0,300,0,H,[(0,'#0C3A4A',1),(1,'#041822',1)]);c.paint();r=random.Random(7)
            for k in range(70): x=r.uniform(-100,1180);y=r.uniform(300,1950);p.arc(x,y,24,math.pi*1.2,math.pi*1.8,'#3E8C98',5) if math.sin(t*2+k)>-.2 else None
            c.save();c.translate(560,960);p.poly([(-64,-210),(64,-210),(64,140),(0,230),(-64,140)],'#31536A');p.rr(-46,-190,92,70,8,'#7FA6B8');[p.rr(-40,-90+k*64,80,44,8,'#1D3A4D') for k in range(4)];[(glow(p,a,b,60,'#FFE9A8',.8),p.ci(a,b,8,'#FFFBE6')) for a,b in((-50,-196),(50,-196),(0,190),(-50,20),(50,20))];c.restore()
            a=-math.pi/2+q*4*math.pi;R_=330;N_=min(2,1+int(q*2));c.save();c.translate(560,960);c.scale(1,1);c.set_dash([26,22]);p.c.new_path();c.arc(0,0,R_,-math.pi/2,-math.pi/2+min(2*math.pi,q*4*math.pi));c.set_line_width(9);p.col('#FFF4C6',.7);c.stroke();c.set_dash([]);c.restore()
            hx,hy=560+R_*math.cos(a),960+R_*math.sin(a);lx,ly=560+190*math.cos(a+.25),960+190*math.sin(a+.25);glow(p,lx,ly,150,'#FFF4C6',.75)
            c.save();c.translate(hx,hy);c.rotate(a+math.pi/2);p.poly([(-20,-9),(-120,-6),(-120,6),(-20,9)],'#F2572B');p.el(10,0,58,32,'#F2572B');p.el(38,0,22,20,'#BFE9F6');p.ci(0,0,98,'#DCE8F8',.25);b=t*26;[p.ln([(-96*math.cos(b+k),-96*math.sin(b+k)),(96*math.cos(b+k),96*math.sin(b+k))],'#E9F0FA',7,.8) for k in(0,math.pi/2)];c.restore()
            p.ci(140,1330,15,SKN);p.ci(140,1326,11,HR);k=(t*1.1)%1;p.arc(140,1330,26+60*k,0,7,'#FF5A4E',6*(1-k)+1)
            p.at(880,620,pop((q-(0 if N_==1 else .5))*n/.25),lambda:(p.ci(0,0,82,'#101A38'),p.tx(str(N_),0,2,110,'#FFD60A')))
        else:
            cam(c,q,(1.14,0,0),(1.26,0,0),t,.014);nightbase(p,t,N2,160,620,.6);X=540+900*(q*1.25-.28);lit=math.exp(-((X-300)/260)**2)*0
            sea(p,860,t,*SEA_2,between={2:lambda r:cone(p,X+240,260,X+330,1010,170,.4),4:lambda r:man(p,500,1020,1.2,'shock' if q<.5 else 'worry',t,tee=False,arms='tread',lx=min(26,max(-10,(X-300)*.05)),shade='#02141C',sa=.5,rim='#FFE9A8')},A=32);c.identity_matrix();c.set_source_rgba(0,.02,.05,.42*ss(.35,.95,q));c.paint()
        vignette(p,.62)
    elif id=='got':
        i,u,n=cut(t,d,(.45,));q=u/n
        if i==0:
            cam(c,q,(1.26,0,0),(1.42,0,0),t,.014);nightbase(p,t,N2,160,620,.5);b=ss(.35,.55,q)
            sea(p,840,t,*SEA_2,between={4:lambda r:(man(p,540,1000,1.3,'tired' if q<.45 else 'shock',t,tee=False,arms=None,ly=-16*b,shade='#02141C',sa=.5*(1-b)+.1,rim='#FFF4C6'),)},A=30);glow(p,540,900,900,'#FFF4C6',.3*b);c.new_path();c.move_to(480,-300);c.line_to(600,-300);c.line_to(1260,2400);c.line_to(-180,2400);c.close_path();lin(p,0,-200,0,1700,[(0,'#FFF9DC',.5*b),(.6,'#FFF4C6',.08*b),(1,'#FFF4C6',.05*b)]);c.fill()
        else:
            cam(c,q,(1.05,0,70),(1.09,0,85),t,.01);nightbase(p,t,N2,160,620);y=840+230*ez(q)
            sea(p,960,t,*SEA_2,between={4:lambda r:(ring(p,460,1330,t,.8,'#FFF4C6',.8),man(p,440,1240,.5,'happy',t,tee=False,arms='up',rim='#FFF4C6',sa=.15,shade='#02141C'))},A=26);cone(p,600,620,520,1340,330,.5)
            p.ln([(600,620),(620,y-90)],'#DCE8F8',6);c.save();c.translate(620,y);c.rotate(.12*math.sin(t*2));c.scale(.42,.42);p.ln([(-40,300),(-70,470),(-60,640)],'#F2572B',80);p.ln([(40,300),(90,450),(60,620)],'#D9461E',80);p.ln([(-60,640),(-130,670)],'#22304F',50);p.ln([(60,620),(130,650)],'#22304F',50);p.ln([(80,80),(150,-60),(40,-190)],'#F2572B',66);p.ln([(-80,90),(-190,200),(-250,300)],'#F2572B',66);p.ci(-250,300,40,'#22304F');p.rr(-120,40,240,290,70,'#F2572B');c.save();c.translate(0,-70);c.scale(.66,.66);p.el(0,6,162,170,'#A9694A');p.ci(0,-40,180,'#FFD23F');p.rr(-150,-60,300,90,40,'#17233D');p.rr(-130,-48,260,64,28,'#8ADCF0');c.restore();c.restore();heli(p,600,560,.82,t,tilt=.02)
        vignette(p,.55)
    elif id=='end':
        i,u,n=cut(t,d,(.25,.53,.76));q=u/n;SP='#FFF4C6'
        if i<3: 
            pass
        if i==0:
            cam(c,q,(1.06,0,10),(1.16,0,-10),t,.014);nightbase(p,t,N2,160,620,.6);glow(p,540,1000,900,SP,.4)
            sea(p,860,t,*SEA_2,between={5:lambda r:(rescuer(p,770,1120,.86,t,'calm',lx=-20),man(p,300,1170,.84,'tired',t,tee=False,arms=None,lx=20,rim=SP,sa=.15,burn=.5))},A=26);p.c.new_path();c.move_to(480,-300);c.line_to(600,-300);c.line_to(1420,2400);c.line_to(-340,2400);c.close_path();lin(p,0,-200,0,1700,[(0,'#FFF9DC',.4),(1,SP,.06)]);c.fill()
        elif i==1:
            cam(c,q,(1.12,0,0),(1.26,0,-10),t,.012);nightbase(p,t,N2,160,620,.5);glow(p,540,900,1000,SP,.5)
            sea(p,860,t,*SEA_2,between={4:lambda r:(man(p,540,990,1.3,'shy',t,tee=False,arms=None,lx=24*math.sin(t*2.2),rim=SP,sa=.1,burn=.7),)},A=26);p.at(820,650,pop((u-.1)/.3),lambda:(p.ci(0,0,84,'#FFFFFF'),p.poly([(-62,40),(-20,74),(-86,110)],'#FFFFFF'),(c.scale(.34,.34),p.poly([(-120,-120),(-50,-140),(50,-140),(120,-120),(200,-20),(130,40),(108,0),(112,150),(-112,150),(-108,0),(-130,40),(-200,-20)],TEE)),p.ln([(-170,-170),(170,170)],'#E8223F',44)))
        elif i==2:
            cam(c,q,(1.14,0,0),(1.24,0,-10),t,.012);nightbase(p,t,N2,160,620,.5);glow(p,540,900,1000,SP,.5)
            sea(p,860,t,*SEA_2,between={4:lambda r:rescuer(p,480,980,1.22,t,'happy',thumb=(u-.1)/.4)},A=26)
        else:
            cam(c,q,(1.1,0,40),(1.28,0,30),t,.006);sky(p,N2);stars(p,t,130,980);moon(p,560,760,210);cloudband(p,900,t,'#0E3446',.7,14,3)
            sea(p,1120,t,*SEA_2,between={3:lambda r:glitter(p,560,1140,1800,t,'#FFF3CF',.8,160,420,36)},A=20);X=430+160*q;Y=700-20*q;heli(p,X,Y,.72,t,tilt=.05)
            by=Y+290-120*ez(q);sw=10*math.sin(t*2);p.ln([(X+10,Y+60),(X+10+sw,by-60)],'#DCE8F8',5);c.save();c.translate(X+10+sw,by);c.scale(1.35,1.35);p.ln([(-84,10),(0,-64),(84,10)],'#DCE8F8',6);p.rr(-90,4,180,76,18,'#E8EEF8');[p.ln([(-70+k*35,10),(-70+k*35,74)],'#8FA6B8',5) for k in range(5)];c.save();c.translate(-24,-18);c.scale(.2,.2);face(p,'happy',t,sa=0,rim=None,drip=False);c.restore();p.rr(-84,10,110,40,18,'#F2572B');c.restore()
        vignette(p,.5)
def sil(p,x,y,s,h,t=0):
    c=p.c;c.save();waterclip(p,x,y,s,t,300);c.translate(x,y);c.scale(s,s);p.rr(-200,210,400,400,120,h);p.rr(-50,100,100,160,20,h);p.ci(0,0,176,h);[p.ci(-110+k*55,-120+16*abs(k-2),52,h) for k in range(5)];c.restore()
def bamboo(p):
    p.rr(-210,-26,420,52,20,'#B9A04A');p.rr(-210,-26,420,20,10,'#DCC873');[p.rr(-120+k*110,-32,18,64,8,'#8A7430') for k in range(3)];p.el(208,0,13,24,'#6E5A24');p.poly([(40,-26),(110,-96),(150,-88),(76,-26)],'#6FA04A')
def surface_over(p,t,surf):
    """bright waterline over a half-submerged figure"""
    pts=[(x,surf+wy(x,t,16,110,1.3,0)) for x in range(-260,W+280,20)];p.ln(pts,'#DDF8FF',13,.9);c=p.c;c.new_path();c.move_to(-260,H+300);[c.line_to(*q) for q in pts];c.line_to(W+260,H+300);c.close_path();lin(p,0,surf,0,surf+500,[(0,'#2A86AE',.34),(1,'#0B3358',.12)]);c.fill()
def music(n,st):
    """low D drone, sparse plucks like sonar, no drums while he is alone; pulse only when the lights appear; warm major for the last exchange"""
    m=Mix(n,21);S=lambda k:st[k][0];E=lambda k:st[k][0]+st[k][1];end=n/SR
    def sh(k,f): return st[k][0]+st[k][1]*f
    # ambience
    m.swell(0,sh('strip',.5),.12);m.under(sh('strip',.5),st['strip'][1]*.5+st['sink'][1],.16);m.splash(E('sink')-.35,.14);m.splash(.16,.3);m.splash(sh('strip',.5)-.05,.2)
    b0=S('back');m.swell(b0,sh('back',.24)-b0+.3,.07);q0=sh('back',.24)
    for j in range(4): [m.pluck(q0+j*.3,x+12,.06,7,.5) for x in(50+[0,5,7,0][j],57+[0,5,7,0][j],66+[0,3,5,0][j])]
    for j in range(5): m.boom(sh('back',.42)+.1+j*.36,.16,.25)
    m.horn(sh('back',.66),1.9,.13);m.swell(sh('back',.68),st['back'][1]*.34,.12);m.splash(sh('back',.68)+.28,.34,1.0)
    m.under(S('jelly'),st['jelly'][1]*.48,.16);m.swell(sh('jelly',.48),st['jelly'][1]*.52,.1)
    for j in range(6): q=T(.12);m.add(sh('jelly',.5)+j*.31,m.band(.12,2500,9000)[:len(q)]*np.exp(-q*26),.16)
    m.riser(S('fin'),st['fin'][1]*.5,.14);m.swell(S('fin'),st['fin'][1]*.5,.1);m.under(sh('fin',.5),st['fin'][1]*.28,.2);m.boom(sh('fin',.5+.28*.42),.75,.9);m.swell(sh('fin',.78),st['fin'][1]*.22+.4,.12)
    m.swell(S('noon'),st['noon'][1],.05,300,2400,2.6);q=T(1.4);m.add(S('noon')+.02,sum(np.exp(-q*3*k)*np.sin(2*np.pi*f*q) for f,k in((1174,1),(1760,1.5),(2350,2.2))),.05);m.horn(sh('noon',.42),1.5,.12)
    m.swell(S('stick'),st['stick'][1],.07,300,2000,2.8)
    for j in range(7): q=T(.07);m.add(sh('stick',.5)+j*.28,m.band(.07,900,4200)[:len(q)]*np.exp(-q*50),.3)
    m.wind(S('lights'),st['lights'][1]+.3,.1);m.swell(S('lights'),st['lights'][1],.08);m.breath(sh('lights',.36),st['lights'][1]*.3,.16,.7,True)
    m.swell(S('swim'),st['swim'][1],.12);[m.splash(S('swim')+.1+j*.508,.2,.45) for j in range(8)];m.breath(S('swim'),st['swim'][1],.07,.75)
    m.heli(S('heli'),st['heli'][1]*.7+.3,.3,.9,.3);m.heli(sh('heli',.7),st['heli'][1]*.3+.4,.15,.1,.4);m.swell(S('heli'),st['heli'][1],.06)
    m.heli(S('got')+.5,E('got')-S('got')-.3,.3,.3,.3);m.boom(sh('got',.45*.42),.55);m.swell(S('got'),st['got'][1],.07)
    m.heli(S('end'),st['end'][1]*.76,.09,.3,.4);m.heli(sh('end',.74),end-sh('end',.74),.22,.3,.8);m.swell(S('end'),end-S('end'),.07)
    # heart
    m.heart(S('hook')+.3,st['hook'][1]-.3,.42,.78);m.heart(S('sink'),st['sink'][1],.5,.62);m.heart(S('fin'),st['fin'][1],.45,.5);m.heart(sh('heli',.7),st['heli'][1]*.3+st['got'][1]*.2,.5,.85)
    # score
    m.boom(0,.5)
    t=0;k=0;ch=[(38,50,53,57),(34,46,53,58),(38,50,55,58),(33,45,52,55)];hot=S('lights')+st['lights'][1]*.62;res=sh('got',.19)
    while t<res:
        L=4.0;e=min(L,res-t);a=ch[k%4];calm=S('back')<=t<sh('back',.5);m.pad(t,e+.5,a,.030,.9,.9);m.pad(t,e+.3,(a[0]-12+12,),.05,.5,.5,trem=.5)
        for j in range(8):
            if t+j*.5<min(res,end) and j in(0,3,5): m.pluck(t+j*.5,(74,77,81,76)[(j+k)%4],.035,3.2,1.6)
        t+=L;k+=1
    t=hot
    while t<sh('heli',.7):
        q=T(.2);f=N(38);j=int(round((t-hot)/.25));m.add(t,np.exp(-q*13)*(np.sin(2*np.pi*f*q)+.5*np.sin(4*np.pi*f*q)+.3*np.sin(6*np.pi*f*q)),.16 if j%2==0 else .1)
        if j%4==0: m.boom(t,.3,.3)
        t+=.25
    m.pad(res,E('got')-res+.4,(38,50,57,62,66),.03,.3,.6)
    for j,a in enumerate(((43,55,59,62),(45,57,61,64),(38,50,57,62,66))):
        L=(end-S('end'))/3;m.pad(S('end')+j*L,L+.6,a,.032,.4,.8)
        for i in range(4): m.pluck(S('end')+j*L+i*L/4,(67,71,74,71,69,73,76,73,66,69,74,78)[j*4+i],.05,3,1.5)
    return m.x
if __name__=='__main__': kit.main(scene,SRC,music)
