# Useful tip: 3 mistakes in product photos (shoe shop)
import ku,math,random,sys
from ku import person,bubble,pill,phone,confetti,k,ez,W,H
K=dict(skin='#D9A074',hair='#2A1C18',style='cap',cap='#FF7A3D',brim='#D9531E',beard=1,top='#2F4B8F',apron=None,iris='#3A2418',neck='#C08558')
def shoe(p,f='#FF5C5C',g='#FFFFFF',a='#FFD60A'):
    p.path([(-190,70),(-205,0,-200,-60,-178,-92),(-130,-100),(-110,-60,-70,-58,-40,-104),(-8,-112),(20,-60,70,-32,120,-18),(190,0,205,30,200,74)],f)
    p.path([(-190,70),(-203,10,-202,-40,-190,-72),(-140,-40,-130,20,-130,70)],a);p.path([(95,74),(100,30,130,10,160,2),(195,14,204,40,200,74)],g,.85)
    p.rr(-204,60,414,48,24,g);p.rr(-204,88,414,22,11,'#C9D0DE');p.ci(-60,10,24,a)
    for i in range(4): p.ln([(-14+i*30,-72+i*17),(20+i*30,-92+i*19)],g,10)
def foot(p,f): p.el(6,-74,64,92,f);p.el(-2,82,52,80,f);p.poly([(-56,-60),(68,-70),(50,90),(-52,90)],f)
def sole(p):
    p.grp(0,0,1.1,lambda:foot(p,'#FFFFFF'));foot(p,'#FFB3A0')
    for i in range(5): p.ln([(-36,-130+i*30),(0,-118+i*30),(42,-130+i*30)],'#E0563F',10)
    for i in range(3): p.ln([(-30,70+i*28),(0,80+i*28),(28,70+i*28)],'#E0563F',10)
def top(p):
    p.grp(0,0,1.1,lambda:foot(p,'#FFFFFF'));foot(p,'#FF5C5C');p.el(0,84,36,56,'#7A2230');p.rr(-24,-70,48,100,18,'#FFD60A')
    for i in range(4): p.ln([(-34,-56+i*24),(34,-56+i*24)],'#FFFFFF',9)
def cross(p,x,y,kk): p.at(x,y,kk,lambda:(p.ci(0,0,62,'#E5283C'),p.ln([(-24,-24),(24,24)],'#FFFFFF',16),p.ln([(-24,24),(24,-24)],'#FFFFFF',16)))
def tick(p,x,y,kk): p.at(x,y,kk,lambda:(p.ci(0,0,62,'#1FB865'),p.ln([(-28,2),(-8,24),(30,-20)],'#FFFFFF',16)))
def photo(p,x,y,w,h,f,fn,r=0,kk=1):
    def d():
        p.rr(-w/2-18,-h/2-6,w+36,h+44,26,'#000000',.18);p.rr(-w/2-18,-h/2-18,w+36,h+36,26,'#FFFFFF');p.c.save();p.c.new_path();p.c.rectangle(-w/2,-h/2,w,h);p.c.clip();p.rr(-w/2,-h/2,w,h,0,f);fn();p.c.restore()
    p.grp(x,y,kk,d,r)
def frm(p,w,h,f='#FFFFFF'):
    for a in(-1,1):
        for b in(-1,1): p.ln([(a*w,b*(h-60)),(a*w,b*h),(a*(w-60),b*h)],f,10)
def shelf(p,wall,sh,flo):
    for y in(700,960,1220):
        p.rr(0,y,W,20,0,sh)
        for i in range(4): p.grp(140+i*266,y-42,.4,lambda:shoe(p,('#4CC3FF','#FFB020','#2EB872','#B98CFF')[(i+y//260)%4]))
    p.rr(-20,1500,W+40,460,0,flo)
def tip(p,t,at,txt): pill(p,540,1610,k(t,at),txt,'#1FB865',w=960,h=124,z=50)
def s1(p,t,d):
    p.bg('#6A4BC7','#3A2380');shelf(p,'','#8D73DB','#2A1860')
    person(p,540,1330,.95,'shock',t,K,arms=[((-215,420),(-250,130)),((215,420),(250,130))]);p.rr(-20,1660,W+40,340,0,'#46309A')
    def f():
        p.grp(20,20,1.25,lambda:shoe(p,'#5A2A34','#6E6A78','#6B5A20'));p.rr(-400,-240,800,480,0,'#0A0716',.18)
        for i in range(3): p.grp(-14+i*14,14,1.25,lambda:p.rr(-200,60,410,40,20,'#8D8AA0',.18))
    photo(p,540,800,740,440,'#2A2438',f,-.04+.015*math.sin(t*3),ku.pop(.6+t/.4))
    for i,x in enumerate((300,540,780)): cross(p,x,1080,k(t,.5+i*.3,.35))
def light(p,t,d):
    p.bg('#33415F' if t<d*.42 else '#4CB8F0','#1C2540' if t<d*.42 else '#BDEBFF')
def s2(p,t,d):
    m=d*.42;on=t>m;u=ez((t-m)/.6) if on else 0;light(p,t,d)
    if on:
        p.grp(850,640,k(t,m,.6),lambda:([p.ln([(math.cos(a+t)*120,math.sin(a+t)*120),(math.cos(a+t)*165,math.sin(a+t)*165)],'#FFE27A',16) for a in[i*math.pi/4 for i in range(8)]],p.ci(0,0,98,'#FFD60A')))
    else:
        p.ci(850,640,80,'#F6EFC8');p.ci(885,615,72,'#2E3B58')
    p.rr(-20,1500,W+40,460,0,'#2C7A4B' if on else '#182038')
    def f():
        p.rr(-400,90,800,200,0,'#D9B48A' if on else '#171422');p.grp(0,20,1.25,lambda:shoe(p));
        if u<1: p.rr(-400,-260,800,520,0,'#0B0820',.8*(1-u))
        p.c.save();frm(p,350,205,'#FFFFFF');p.c.restore()
    photo(p,500,920,760,460,'#EAF6FF',f,-.02)
    person(p,810,1400,.62,'worry' if not on else 'happy',t,K,arms=[((-215,420),(-190,250))],look=-1);p.rr(-20,1690,W+40,300,0,'#22613B' if on else '#121829')
    cross(p,160,1160,k(t,.6)) if not on else tick(p,160,1160,k(t,m+.2));tip(p,t,m+.35,'Gündüz, pəncərə yanında çəkin')
def s3(p,t,d):
    m=d*.42;on=t>m;u=max(0,t-m);p.bg('#FF8A5C' if on else '#C76A55','#FFD08A' if on else '#8A4038');p.rr(-20,1500,W+40,460,0,'#B4552E')
    def f():
        if on: p.rr(-400,90,800,200,0,'#E9EDF5')
        q=u*u*2600
        J=[(-260,-90,lambda:(p.rr(-60,-90,120,180,16,'#4C7DFF'),p.rr(-60,-40,120,50,0,'#FFFFFF'))),(250,-100,lambda:(p.ci(0,0,80,'#2EB872'),p.ci(0,0,40,'#1B8A52'))),(-90,-150,lambda:(p.rr(-90,-40,180,80,10,'#B98CFF'),p.ln([(-70,0),(70,0)],'#FFFFFF',8))),(110,-150,lambda:(p.poly([(-60,60),(60,60),(0,-70)],'#FFB020'))),(-290,140,lambda:(p.rr(-70,-50,140,100,40,'#F05B8A'))),(290,130,lambda:(p.rr(-30,-110,60,200,14,'#17A398'),p.rr(-16,-140,32,40,6,'#0B5C66'))),(-30,190,lambda:(p.rr(-150,-24,300,48,20,'#7A4A24')))]
        for i,(x,y,g) in enumerate(J):
            a=math.atan2(y,x)
            if q<900: p.grp(x+math.cos(a)*q,y+math.sin(a)*q,1.1,g,(i-3)*.12+u*3+(.03*math.sin(t*6+i)))
        p.grp(0,20,1.25,lambda:shoe(p));frm(p,350,205,'#1C2540' if on else '#FFFFFF')
    photo(p,580,900,760,460,'#FFFFFF' if on else '#8E7A6A',f,.02)
    person(p,270,1390,.62,'worry' if not on else 'happy',t,K,arms=[((215,420),(190,250))],look=1);p.rr(-20,1690,W+40,300,0,'#97431F')
    cross(p,900,1150,k(t,.6)) if not on else tick(p,900,1150,k(t,m+.2));tip(p,t,m+.35,'Sadə, açıq fon seçin')
def s4(p,t,d):
    m=d*.36;on=t>m;p.bg('#17A398','#0A5F6B');p.rr(-20,1500,W+40,460,0,'#084A55')
    u=ez((t-m)/.5) if on else 0
    photo(p,540,790,700-120*u,420-90*u,'#E9F7F5',lambda:p.grp(0,15,1.2-.2*u,lambda:shoe(p)),0)
    if on:
        photo(p,250,1220,330,380,'#FFF1D6',lambda:p.grp(0,0,.95,lambda:top(p)),-.04,k(t,m+.35));photo(p,830,1220,330,380,'#E8E4FF',lambda:p.grp(0,0,.95,lambda:sole(p)),.04,k(t,m+.75))
        for x,y,s,a in((540,1010,'Yandan',.1),(250,1450,'Üstdən',.5),(830,1450,'Altdan',.9)): pill(p,x,y,k(t,m+a),s,'#0B0F22',w=270,h=80,z=40)
    person(p,540,1430,.5 if on else .72,'happy' if on else 'worry',t,K);p.rr(-20,1650,W+40,340,0,'#0D6A75')
    if not on: cross(p,880,1000,k(t,.5));bubble(p,540,1110,k(t,.7),'Altı necədir?','Müştəri · indi','#FFB020',w=600)
    tip(p,t,m+1.2,'Ən azı 3 tərəfdən çəkin')
def s5(p,t,d):
    p.bg('#FFC247','#FF8F6B');r=random.Random(1)
    for i in range(16): p.ci(r.random()*W,r.random()*H,r.choice([20,34,50]),'#FFFFFF',.16)
    person(p,850,1330,.72,'happy',t,K,arms=[((-215,420),(-230,180))]);p.rr(-20,1620,W+40,400,0,'#D9653F')
    confetti(p,t-1.4,640,1000,5)
    I=[(n,'',(lambda f:lambda:p.grp(0,0,.56,lambda:shoe(p,f)))(f)) for n,f in(('Qırmızı','#FF5C5C'),('Mavi','#4C9DFF'),('Yaşıl','#2EB872'),('Bənövşəyi','#9A6BFF'))]
    phone(p,390,1060,.97,'Ayaqqabı mağazası','#2F4B8F',I,t,'sizin adınız.az',t0=.25)
def deco(p,t):
    for i,f in enumerate(('#FF5C5C','#4C9DFF','#2EB872','#FFB020')): p.grp(160+i*253,1530-18*abs(math.sin(t*3+i*.8)),k(t,.9+i*.12)*.52,lambda:shoe(p,f))
S=[(3.8,'Məhsul şəklində\n3 səhv',s1),(5,'1-ci səhv:\nqaranlıq şəkil',s2),(5,'2-ci səhv:\nqarışıq fon',s3),(5.6,'3-cü səhv:\ntək bir şəkil',s4),(4.4,'Yaxşı şəkillərə\nöz saytınız yaraşır',s5),(4.8,'Məhsullarınız\nsaytda görünsün',ku.endcard('#3B4FC4','#1B1450',deco))]
if __name__=='__main__': ku.build(S,sys.argv[1],None,hits=(6.1,11.1,16.1,20.8),wipe='#FF7A3D',shots=sys.argv[2] if len(sys.argv)>2 else None,key=5,bpm=108,seed=2)
