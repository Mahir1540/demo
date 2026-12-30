# Story (T): nuts and dried fruit shop on 31 December. The customer is 50 metres away and cannot find it
import ku,math,random,sys
from ku import person,bubble,pill,confetti,k,ez,W,H
C=dict(skin='#F0BE94',hair='#2B1D1A',style='short',top='#E4572E',iris='#4A7A3A',neck='#D29A6E')          # customer Elvin
V=dict(skin='#E3A97C',hair='#5B4A42',style='bald',top='#2F6F4F',apron='#FFF1D6',pocket='#E9B872',iris='#6B4423',neck='#C98A5C',brow='#5B4A42') # owner Vaqif
def on_head(p,x,y,s,t,fn):
    c=p.c;c.save();c.translate(x,y+7*math.sin(t*2.3+x));c.scale(s,s);c.rotate(.035*math.sin(t*1.7+x*.01));fn();c.restore()
def beanie(p):
    p.ci(0,-262,52,'#FFFFFF');p.path([(-204,-70),(-215,-285,215,-285,204,-70)],'#17A2B8')
    for i in(-2,-1,0,1,2): p.poly([(i*70-24,-130),(i*70,-172),(i*70+24,-130)],'#FFFFFF',.85)
    p.rr(-216,-112,432,66,33,'#0E7C8E')
def elvin(p,x,y,s,m,t,**a):
    person(p,x,y,s,m,t,C,**a);on_head(p,x,y,s,t,lambda:beanie(p))
    q=y+7*math.sin(t*2.3+x);p.rr(x-150*s,q+180*s,300*s,84*s,42*s,'#FFD60A');p.rr(x+46*s,q+215*s,72*s,190*s,20*s,'#F0BE00')
def vaqif(p,x,y,s,m,t,**a):
    person(p,x,y,s,m,t,V,**a)
    def f():
        p.path([(0,66),(-30,52,-96,62,-118,104),(-80,108,-30,112,0,86)],'#5B4A42');p.path([(0,66),(30,52,96,62,118,104),(80,108,30,112,0,86)],'#5B4A42')
        for q in(-1,1): p.ci(q*178,-62,30,'#5B4A42');p.ci(q*186,-22,24,'#5B4A42')
        p.el(-60,-128,46,18,'#FFFFFF',.28)
    on_head(p,x,y,s,t,f)
def snow(p,t,n=50,a=.85,w=0):
    r=random.Random(8)
    for i in range(n): v=r.uniform(90,220);p.ci((r.random()*W+w*t+30*math.sin(t+i))%W,(r.random()*H+t*v)%H,r.choice([5,8,11]),'#FFFFFF',a)
def pin(p,f='#FF2D46',q='?'):
    p.path([(0,70),(-24,30,-62,6,-62,-32),(-62,-112,62,-112,62,-32),(62,6,24,30,0,70)],f);p.ci(0,-32,42,'#FFFFFF')
    if q: p.tx(q,0,-32,62,f)
# nuts and dried fruit
def walnut(p): p.el(0,0,34,30,'#C08A52');p.arc(0,0,20,1.7,4.6,'#8A5A2E',5);p.ln([(0,-28),(0,28)],'#8A5A2E',5);p.arc(0,0,20,-1.4,1.4,'#8A5A2E',5)
def pist(p): p.el(0,0,34,22,'#E9D3A6');p.el(4,-3,24,10,'#8BBF4D')
def almond(p): p.path([(-36,0),(-20,-30,20,-24,38,0),(20,24,-20,30,-36,0)],'#B5703A');p.ln([(-18,-4),(16,-3)],'#8A4F22',4)
def apric(p): p.el(0,0,34,28,'#FF9F1C');p.el(-6,-6,16,11,'#FFC46B')
def raisin(p): p.el(0,0,24,18,'#5A2A4A');p.arc(0,0,10,2.6,5,'#8A4A72',4)
NUT=[('Qoz',walnut),('Püstə',pist),('Badam',almond),('Ərik qurusu',apric),('Kişmiş',raisin)]
def bowl(p,fn,f='#2B6CB0'):
    r=random.Random(5)
    for x,y in((-70,-22),(-24,-30),(24,-30),(70,-22),(-46,-58),(0,-64),(46,-58),(-20,-90),(22,-90)): p.grp(x,y,1,lambda:fn(p),r.uniform(-.8,.8))
    p.path([(-122,-14),(-112,90,-60,104,0,104),(60,104,112,90,122,-14)],f);p.rr(-128,-26,256,26,13,f);p.rr(-128,-26,256,26,13,'#FFFFFF',.3)
BF=('#D64550','#2B6CB0','#2A9D8F','#7A4FBF','#E07A1F')
def house(p,x,y,w,h,f,seed):
    p.rr(x,y,w,h,6,f);r=random.Random(seed)
    for i in range(int(w//85)):
        for j in range(int(h//120)): p.rr(x+26+i*85,y+34+j*120,42,62,6,'#FFE08A' if r.random()<.55 else '#22366E')
def badge(p,x,y,n,t):
    def d():
        for j in range(2): u=(t*.9+j*.5)%1;p.ci(0,0,150+85*u,'#FF2D46',.35*(1-u))
        p.ci(5,12,158,'#000000',.2);p.ci(0,0,158,'#FFFFFF');p.ci(0,0,142,'#FF2D46');p.tx(str(n),0,-20,150,'#FFFFFF');p.tx('dəqiqə',0,72,42,'#FFFFFF')
    p.grp(x,y,1+.05*abs(math.sin(t*7)),d,.08*math.sin(t*19)*max(.25,1-t/2))
def s1(p,t,d):
    p.bg('#3D74D6','#13235C')
    for i,(x,w,h) in enumerate(((-30,230,820),(200,250,620),(640,220,700),(850,270,900))): house(p,x,1560-h,w,h,('#2C4C9E','#35579F')[i%2],i)
    p.rr(-20,1540,W+40,420,0,'#DCE8FF')
    elvin(p,440+9*math.sin(t*28)*max(0,1-t),1130,1.32+.05*math.sin(t*5),'shock',t,look=2.0*math.sin(t*7));snow(p,t,56,.9,-120)
    for i,(x,y) in enumerate(((110,660),(965,1060),(90,1010))): p.grp(x,y-22*abs(math.sin(t*5+i)),k(t,-.3+i*.35,.3)*(1.15 if i else 1),lambda:pin(p,('#FF7A00','#7A4FBF','#17A2B8')[i]),.1*math.sin(t*6+i))
    badge(p,860,745,min(20,13+int(t*7)),t)
    for i,(s,x,y,c,a) in enumerate((('«Yeriniz haradadır?»',360,1500,'#4C7DFF',-.4),('«Bankın yanındayam»',710,1630,'#2EB872',.5),('«Burada mağaza yoxdur!»',400,1760,'#E54B73',1.1))): bubble(p,x+5*math.sin(t*9+i),y,k(t,a,.3),s,None,c,w=680,z=42)
    ku.tag(p)
def s2(p,t,d):
    p.bg('#FFD071','#F2913A')
    for y in(790,1010):
        p.rr(0,y,W,18,0,'#9A5A22')
        for i in range(5): p.grp(110+i*215,y-80,.76,lambda:bowl(p,NUT[(i+y//200)%5][1],BF[(i+y//200)%5]))
    a=16*math.sin(t*10);vaqif(p,500,1205,.9,'happy' if t%1.6>.5 else 'calm',t,arms=[((-215,420),(-150,300+a)),((215,420),(150,300-a))],look=-1)
    p.rr(-20,1560,W+40,400,0,'#8A4B1E');p.rr(-20,1560,W+40,28,0,'#B36A2E')
    # scales, nuts falling onto the pan
    p.rr(330,1500,340,74,18,'#4A5568');p.rr(420,1514,160,46,10,'#0B1B12');p.tx(f'{min(950,int(t*420)):d} q',500,1537,34,'#7DF0B4');p.rr(300,1470,400,30,15,'#CBD5E0')
    for i in range(10):
        u=(t-.15-i*.17)/.4;X=370+(i*53)%260;Y=1448-(26 if i>5 else 0)
        if u>0: p.grp(X,Y-130*(1-min(1,u)**2),.95,lambda:NUT[i%5][1](p),i)
    # phone ringing on the counter, unseen
    def ph():
        p.rr(-80,-135,160,270,28,'#0B0E1C');p.rr(-66,-117,132,234,16,'#EAF2FF')
        for j in range(3): p.rr(-48,-74+j*56,96,42,12,'#25C866' if t>j*.6 else '#D5DEEC')
        p.ci(74,-124,54,'#FF2D46');p.tx(str(min(5,2+int(t*1.4))),74,-124,62,'#FFFFFF')
    p.grp(885,1590,1.1,ph,.14+.06*math.sin(t*34))
    for j in(-1,1): m=(0 if j>0 else math.pi);p.arc(885,1590,180+14*math.sin(t*20),m-.35,m+.35,'#FFFFFF',10)
    bubble(p,365,1715,k(t,.9,.3),'«Hansı küçə?»','Müştəri · indi','#E54B73',w=560,z=44)
    ku.tag(p)
def face(p,mood,t):
    p.ci(0,0,82,'#FFFFFF');c=p.c;c.save();c.new_path();c.arc(0,0,74,0,7);c.clip();p.ci(0,0,80,'#9CC9FF');c.scale(.34,.34);person(p,0,30,1,mood,.5,C);c.translate(0,30);beanie(p);c.restore()
def s3(p,t,d):
    p.bg('#7ED9B4','#2F9C78')
    c=p.c;c.save();p.rr(48,556,984,964,54,'#000000',.15);p.rr(48,544,984,964,54,'#FFFFFF');c.new_path();c.rectangle(68,564,944,924);c.clip()
    p.rr(68,564,944,924,0,'#F3EFE4')
    for x,y,w,h,f in((68,564,250,250,'#CDE9C4'),(420,564,250,250,'#E5DCCB'),(772,564,260,250,'#E5DCCB'),(68,916,250,250,'#E5DCCB'),(772,916,260,250,'#CDE9C4'),(68,1268,250,240,'#E5DCCB'),(420,1268,250,240,'#CDE9C4'),(772,1268,260,240,'#E5DCCB'),(420,916,250,250,'#E5DCCB')): p.rr(x,y,w,h,22,f)
    for a,b in(((68,865),(1012,865)),((68,1217),(1012,1217)),((369,564),(369,1488)),((721,564),(721,1488))): p.ln([a,b],'#FFFFFF',74);p.ln([a,b],'#D9DEE8',5)
    # path: comes up, stops 50 m from the shop, turns away to another shop
    K=[(0,(369,1440)),(.7,(369,1217)),(1.25,(560,1217)),(2.0,(560,1217)),(2.75,(721,1217)),(3.2,(721,1288))]
    pos=lambda q:next(((A[0]+(B[0]-A[0])*(q-a)/(b-a),A[1]+(B[1]-A[1])*(q-a)/(b-a)) for (a,A),(b,B) in zip(K,K[1:]) if a<=q<b),K[-1][1])
    for i in range(int(t/.07)): X,Y=pos(i*.07);p.ci(X,Y,8,'#4C7DFF')
    c.restore()
    p.grp(545,1030,k(t,.1),lambda:(p.rr(-105,-85,210,170,18,'#FFF1D6'),p.grp(0,-2,.62,lambda:bowl(p,walnut,'#D64550'))));p.grp(545,900,k(t,.3)*.95,lambda:pin(p,'#FF2D46',''));p.ci(545,870,17,'#FF2D46')
    p.at(545,772,k(t,.45),lambda:(p.rr(-195,-38,390,76,38,'#0B0F22'),p.tx('Vaqifin mağazası',0,0,38,'#FFFFFF',mw=350)))
    if 1.1<t: 
        for i in range(5): p.ci(600,1125+i*17,5,'#FF2D46')
        p.at(715,1105,k(t,1.15,.3),lambda:(p.rr(-105,-48,210,96,30,'#FFD60A'),p.tx('50 metr',0,0,46,'#15172B')))
    p.at(866,1430,k(t,.6),lambda:(p.rr(-125,-44,250,88,30,'#7A4FBF'),p.tx('Başqa mağaza',0,0,34,'#FFFFFF',mw=220)))
    X,Y=pos(t);sh=8*math.sin(t*30) if 1.3<t<2 else 0;p.grp(X+sh,Y,.95,lambda:face(p,'shock' if 1.25<t<2.05 else 'worry',t))
    if 1.3<t<2.05: p.grp(X-85,Y-85,k(t,1.3,.2),lambda:p.tx('?',0,0,130,'#FF2D46'))
    bubble(p,540,1625,k(t,2.3,.35),'«Tapmadım, başqa yerdən aldım»','Müştəri · 18:40','#FF2D46','#FFE3E6',w=900,z=44);ku.tag(p)
def s4(p,t,d):
    p.bg('#FF9DB0','#D43D70');snow(p,t,26,.5)
    c=p.c;c.save();c.translate(540,1105);c.scale(1.07,1.07)
    p.rr(-322,-522,660,1080,80,'#000000',.2);p.rr(-330,-535,660,1080,80,'#0B0E1C');p.rr(-302,-507,604,1024,56,'#FFFFFF');p.rr(-80,-492,160,30,15,'#0B0E1C')
    p.rr(-270,-446,540,48,24,'#EEF1F6');p.tx('sizin adınız.az',0,-422,25,'#667088',mw=460);p.rr(-280,-384,560,80,24,'#2F6F4F');p.tx('Çərəz mağazası',0,-344,42,'#FFFFFF',mw=500)
    def mp():
        p.rr(-280,-200,560,400,30,'#F3EFE4');c.save();c.new_path();c.rectangle(-280,-196,560,392);c.clip()
        for x,y,w,h,f in((-270,-190,150,120,'#CDE9C4'),(-60,-190,150,120,'#E5DCCB'),(150,-190,120,120,'#E5DCCB'),(-270,-10,150,190,'#E5DCCB'),(-60,-10,150,190,'#CDE9C4'),(150,-10,120,190,'#E5DCCB')): p.rr(x,y,w,h,14,f)
        for a,b in(((-280,-40),(280,-40)),((-90,-200),(-90,200)),((120,-200),(120,200))): p.ln([a,b],'#FFFFFF',44)
        c.restore();R=[(-90,150),(-90,-40),(120,-40),(120,-110)];u=max(0,(t-1.75)/.8);L=[math.dist(a,b) for a,b in zip(R,R[1:])];g=min(1,u)*sum(L);pts=[R[0]]
        for a,b,l in zip(R,R[1:],L):
            q=min(1,g/l);pts.append((a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q));g-=l
            if g<=0: break
        if u>0: p.ln(pts,'#1F6FEB',20)
        p.ci(*pts[-1],25,'#FFFFFF');p.ci(*pts[-1],18,'#1F6FEB');p.grp(120,-128-14*abs(math.sin(t*4)),.72,lambda:(pin(p,'#FF2D46',''),p.ci(0,-32,17,'#FF2D46')))
    p.at(0,-80,k(t,.1),mp)
    p.at(0,180,k(t,.35),lambda:(p.tx('Ünvan və xəritə',-270,-22,38,'#161A2C',al='l',mw=530),p.tx('Açıqdır: 09:00–21:00',-270,30,34,'#1F8F5A',al='l',mw=530)))
    q=1-.09*max(0,1-abs(t-1.7)/.2);p.at(0,300,k(t,.6)*q,lambda:(p.rr(-270,-50,540,100,50,'#1F6FEB'),p.tx('Yol göstər',0,0,42,'#FFFFFF')))
    p.at(0,420,k(t,.8),lambda:(p.rr(-270,-50,540,100,50,'#25C866'),p.tx('WhatsApp-a yaz',0,0,42,'#FFFFFF')))
    if .9<t<2.4:
        u=ez((t-.9)/.7);w=(t-1.7)/.45
        if 0<w<1: p.arc(170,312,34+110*w,0,7,'#1F6FEB',10*(1-w)+1)
        p.rr(140+150*(1-u),312+220*(1-u),60,200,30,'#F0BE94');p.rr(150+150*(1-u),320+220*(1-u),40,42,17,'#FFE3CB')
    c.restore();confetti(p,t-2.6,540,1000,6)
    pill(p,540,1715,k(t,2.55),'Müştəri özü gəlib çatır','#FFD60A','#15172B',w=780,h=112,z=50);ku.tag(p)
def deco(p,t):
    for i in range(4): p.grp(160+i*253,1440-22*abs(math.sin(t*3+i*.8)),k(t,.9+i*.12)*.86,lambda:bowl(p,NUT[i][1],BF[i]))
S=[(2.8,'«20 dəqiqədir\nsizi axtarıram!»',s1),(3.4,'Vaqif çərəz çəkirdi,\nmesajı görmədi',s2),(4.2,'50 metr qalmışdı.\nTapmadı və getdi',s3),(4.0,'Saytda xəritə\nyolu göstərir',s4),(3.6,'Belə bir mağaza sahibi\ntanıyırsınız?',ku.endcard2('#8A3B12','#2B0F2E','T',deco))]
if __name__=='__main__': ku.build(S,sys.argv[1],None,hits=(.1,.5,1.1,4.0,7.6,8.7,12.1,13.0),wipe='#FFFFFF',shots=sys.argv[2] if len(sys.argv)>2 else None,times=(.01,.45,.95),key=5,bpm=124,seed=9)
