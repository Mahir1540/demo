# Story (T): gift shop, 31 December, 30 messages and no answer
import ku,math,random,sys
from ku import person,bubble,pill,phone,confetti,k,ez,W,H
N=dict(skin='#F6CDA8',hair='#7A2E1E',style='bob',top='#F2B632',knit='#FFFFFF',glasses='#1D4E5F',iris='#2F7D5B',neck='#DDA67F',brow='#5E2115')
def gift(p,f='#E5283C',g='#FFD60A'):
    p.rr(-95,-50,190,150,16,f);p.rr(-108,-82,216,56,14,f);p.rr(-108,-34,216,8,0,'#000000',.15);p.rr(-19,-82,38,182,4,g)
    p.path([(0,-82),(-30,-150,-110,-150,-90,-100),(-80,-80,-30,-80,0,-82)],g);p.path([(0,-82),(30,-150,110,-150,90,-100),(80,-80,30,-80,0,-82)],g);p.ci(0,-86,17,'#FFF3B0')
def candle(p,f='#B98CFF'):
    p.el(0,92,100,16,'#D5DAE6');p.rr(-55,-35,110,125,18,f);p.el(0,-35,55,15,'#FFFFFF',.55);p.ln([(0,-38),(0,-62)],'#3A2418',7);p.path([(0,-128),(32,-92,28,-58,0,-56),(-28,-58,-32,-92,0,-128)],'#FF9F1C');p.el(0,-74,11,16,'#FFF3B0')
def mug(p,f='#2EB8A6'):
    p.arc(68,15,38,-1.5,1.5,f,18);p.rr(-75,-62,150,155,26,f);p.el(0,-60,75,16,'#5A2F1E');p.path([(0,60),(-50,20,-36,-14,0,8),(36,-14,50,20,0,60)],'#FFFFFF')
def globe(p,t=0):
    p.ci(0,-20,92,'#BFE9FF');p.el(0,45,72,26,'#FFFFFF');p.poly([(-42,40),(42,40),(0,-70)],'#1F9D61');p.rr(-8,38,16,18,2,'#7A4A24')
    for i in range(6): p.ci(-60+i*24,-70+(i*47)%80,6,'#FFFFFF')
    p.rr(-75,60,150,42,14,'#C8372D')
def tree(p,x,y,s,t):
    def d():
        p.rr(-26,150,52,90,6,'#6B3E22')
        for w,a,b in((230,-20,170),(185,-130,40),(130,-240,-70)): p.poly([(-w,b),(w,b),(0,a-90)],'#1F8F5A' if w!=185 else '#27A568')
        for i,(X,Y) in enumerate(((-120,140),(0,120),(130,135),(-80,15),(60,5),(-30,-95),(40,-110),(0,40))): p.ci(X,Y,17,('#FF5C5C','#FFD60A','#4CC3FF')[(i+int(t*3))%3])
        q=[(math.sin(i*math.pi/5)*(48 if i%2==0 else 21),-335-math.cos(i*math.pi/5)*(48 if i%2==0 else 21)) for i in range(10)];p.poly(q,'#FFD60A')
    p.at(x,y,s,d)
def lights(p,t,y=560):
    pts=[(i*60-30,y+44*math.sin((i%6)/6*math.pi)) for i in range(20)];p.ln(pts,'#0B0F22',6,.6)
    for i,(X,Y) in enumerate(pts):
        if i%2: on=(i//2+int(t*3))%2;f=('#FFD60A','#FF7AA2','#7DF0B4','#8FD8FF')[i//2%4];p.ci(X,Y+20,30,f,.25*on);p.ci(X,Y+20,16,f,1 if on else .5)
def snow(p,t,n=46,a=.8):
    r=random.Random(7)
    for i in range(n): v=r.uniform(60,150);p.ci((r.random()*W+30*math.sin(t+i))%W,(r.random()*H+t*v)%H,r.choice([5,7,10]),'#FFFFFF',a)
def badge(p,x,y,s,t):
    def d():
        for j in range(2): u=(t*.9+j*.5)%1;p.ci(0,0,150+90*u,'#FF2D46',.35*(1-u))
        p.ci(5,12,158,'#000000',.2);p.ci(0,0,158,'#FFFFFF');p.ci(0,0,142,'#FF2D46');p.tx('30',0,-18,150,'#FFFFFF');p.tx('mesaj',0,76,44,'#FFFFFF')
    p.grp(x,y,s*(1+.05*abs(math.sin(t*7))),d,.09*math.sin(t*19)*max(.25,1-t/2))
def s1(p,t,d):
    p.bg('#7B4DE0','#331A86');tree(p,130,1150,1.15,t);snow(p,t,a=.55)
    z=1.32+.16*ez(t/1.1);person(p,500,1130,z,'shock',t,N);p.rr(-20,1700,W+40,240,0,'#241060')
    badge(p,850,740,1.02,t)
    B=[('«Salam, hədiyyə qalıb?»',320,1470),('«Neçəyədir?»',760,1560),('«Bu gün götürə bilərəm?»',380,1660),('«Alo? Kimsə var?»',720,1755)]
    for i,(s,x,y) in enumerate(B): bubble(p,x+6*math.sin(t*9+i),y,ku.pop((t+.45-i*.42)/.35),s,None,('#E54B73','#2EB872','#4C7DFF','#FFB020')[i],w=600,z=38)
    ku.tag(p)
def s2(p,t,d):
    p.bg('#1C8C82','#0C4A52');lights(p,t)
    for y in(800,1010):
        p.rr(0,y,W,18,0,'#0A3E45')
        for i in range(6): p.grp(90+i*180,y-46,.46,lambda:(gift(p,('#E5283C','#FFD60A','#7A5CE0')[i%3],('#FFD60A','#E5283C','#FFFFFF')[i%3]) if (i+y//210)%3==0 else candle(p,'#FF9EB8') if (i+y//210)%3==1 else mug(p,'#FF8A5C')))
    a=18*math.sin(t*9);person(p,540,1170,.9,'worry',t,N,arms=[((-215,420),(-130,330+a)),((215,420),(130,330-a))],look=math.sin(t*2))
    p.rr(-20,1540,W+40,420,0,'#8A5230');p.rr(-20,1540,W+40,28,0,'#B4713F')
    n=int(t/.7)
    for i in range(min(n+1,6)):
        u=ez((t-i*.7)/.6);x=540+(((i%4)-1.5)*225 if i<4 else (-337,337)[i-4])*u;y=1450-(0 if i<4 else 178)
        p.grp(x,y+(1-u)*60,.98*min(1,.5+u),lambda:gift(p,('#E5283C','#7A5CE0','#2F6BE0','#FF7AA2')[i%4],('#FFD60A','#FFFFFF')[i%2]))
    q=.05*math.sin(t*34)
    def ph(): 
        p.rr(-75,-125,150,250,28,'#0B0E1C');p.rr(-62,-108,124,216,16,'#EAF2FF');p.rr(-46,-70,92,34,12,'#25C866');p.rr(-46,-24,92,34,12,'#25C866');p.rr(-46,22,92,34,12,'#25C866');p.ci(68,-118,52,'#FF2D46');p.tx(str(min(30,6+int(t*5.4))),68,-118,50,'#FFFFFF')
    p.grp(880,1690,1.12,ph,.2+q)
    for j in(-1,1): p.arc(880,1690,175+14*math.sin(t*20),(.0 if j>0 else math.pi)-.35,(.0 if j>0 else math.pi)+.35,'#FFE27A',10)
    pill(p,390,1690,k(t,.5),'Telefon susmur...','#FFD60A','#15172B',w=600,h=110,z=48);ku.tag(p)
def s3(p,t,d):
    p.bg('#1A2358','#0A0D2B');snow(p,t,60,.6)
    r=random.Random(5)
    person(p,540,1420,.92,'worry' if t<3.1 else 'shock',t,N,arms=[((-215,420),(-205,130)),((215,420),(205,130))] if t>3.1 else ());p.rr(-20,1770,W+40,200,0,'#070920')
    M=[('«Salam, hədiyyə qalıb?»','Müştəri · 18:05','#4C7DFF','#FFFFFF'),('«Qiyməti yazın, zəhmət olmasa»','Müştəri · 19:20','#FFB020','#FFFFFF'),('«Cavab yoxdur...»','Müştəri · 21:10','#8D93A8','#FFFFFF'),('«Başqa yerdən aldım.»','Müştəri · 22:30','#FF2D46','#FFD9DE')]
    for i,(a,b,c,f) in enumerate(M): bubble(p,540,600+i*158,k(t,.2+i*.95),a,b,c,f,w=860,z=43)
    ku.tag(p)
def s4(p,t,d):
    p.bg('#FF9EB8','#FF6F61');snow(p,t,30,.5)
    person(p,850,1330,.74,'happy',t,N,arms=[((-215,420),(-230,170))]);p.rr(-20,1660,W+40,300,0,'#B8364B')
    confetti(p,t-2.6,650,1000,5)
    I=[('Hədiyyə qutusu','35 AZN',lambda:p.grp(0,14,.84,lambda:gift(p))),('Ətirli şam','15 AZN',lambda:p.grp(0,14,.84,lambda:candle(p))),('Fincan','12 AZN',lambda:mug(p)),('Qar kürəsi','25 AZN',lambda:globe(p))]
    phone(p,385,1090,1,'Hədiyyə mağazası','#6A3FD0',I,t,'sizin adınız.az',t0=.2,tap=2.5)
    bubble(p,700,1700,k(t,2.9),'Yeni sifariş: Fincan','WhatsApp · indi','#25C866','#DDFBE8',w=680,z=42);ku.tag(p)
def deco(p,t):
    G=(lambda:gift(p),lambda:candle(p),lambda:mug(p),lambda:globe(p))
    for i,g in enumerate(G): p.grp(160+i*253,1440-22*abs(math.sin(t*3+i*.8)),k(t,.9+i*.12)*.8,g)
S=[(4,'31 dekabr, 23:40.\n30 mesaj, 0 cavab',s1),(4.8,'Nərgiz bütün günü\nhədiyyə qablaşdırırdı',s2),(5.2,'Müştərilər isə\ncavab gözləyirdi',s3),(5,'Saytda müştəri\nqiyməti özü görür',s4),(4.6,'Suallara saytınız\ncavab versin',ku.endcard2('#0F6E6A','#08283F','T',deco))]
if __name__=='__main__': ku.build(S,sys.argv[1],None,hits=(.1,.5,.95,9.2,16.9),wipe='#FFFFFF',shots=sys.argv[2] if len(sys.argv)>2 else None,times=(.01,.45,.95),key=2,bpm=120,seed=3)
