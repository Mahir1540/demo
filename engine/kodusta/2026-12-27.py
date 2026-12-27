# Toy shop before New Year, before/after: the same "Neçəyədir?" 40 times a day
import ku,math,random,sys
from ku import person,bubble,pill,phone,confetti,k,ez,W,H
N=dict(skin='#F0BC94',hair='#7A2E1E',style='curly',top='#1F9E8F',apron='#FFD166',pocket='#FFFFFF',iris='#3E7B4F',brow='#5E2115')
A=dict(skin='#E9B189',hair='#2B2230',style='bob',top='#7B5BD6',iris='#4A2C1A')
C=dict(skin='#F3C6A0',hair='#3B2417',style='pony',top='#FF7A59',band='#4CC3FF',iris='#4A2C1A')
def bear(p):
    for q in(-1,1): p.ci(q*62,-82,32,'#A9683A');p.ci(q*62,-82,17,'#E8B98C');p.ci(q*78,52,30,'#A9683A')
    p.el(0,62,76,66,'#A9683A');p.el(0,70,44,42,'#E8B98C');p.ci(0,-38,74,'#A9683A');p.el(0,-16,36,28,'#F1CFA8')
    for q in(-1,1): p.ci(q*28,-50,9,'#2A1A22')
    p.el(0,-28,12,8,'#2A1A22');p.arc(0,-18,13,.3,2.8,'#2A1A22',5);p.poly([(0,24),(-34,6),(-34,44)],'#E5283C');p.poly([(0,24),(34,6),(34,44)],'#E5283C')
def car(p):
    p.path([(-62,0),(-50,-62,-30,-66,-10,-66),(20,-66),(48,-66,58,-20,66,0)],'#4CC3FF');p.rr(-44,-52,40,46,10,'#E6F7FF');p.rr(4,-52,40,46,10,'#E6F7FF');p.rr(-112,-8,224,64,28,'#E5283C');p.ci(98,18,11,'#FFD60A')
    for q in(-60,60): p.ci(q,58,30,'#22263A');p.ci(q,58,13,'#D9DEEA')
def cubes(p):
    for x,y,f,s in((-48,46,'#FF7A59','A'),(48,46,'#2EB872','B'),(0,-48,'#7B5BD6','C')): p.rr(x-45,y-45,90,90,14,f);p.rr(x-33,y-33,66,66,10,'#FFFFFF',.9);p.tx(s,x,y,46,f)
def rocket(p):
    p.poly([(-46,20),(-88,84),(-34,66)],'#E5283C');p.poly([(46,20),(88,84),(34,66)],'#E5283C');p.path([(0,-112),(74,-50,58,40,40,72),(-40,72),(-58,40,-74,-50,0,-112)],'#CBD6EA');p.path([(0,-112),(26,-92,44,-66,46,-52),(-46,-52),(-44,-66,-26,-92,0,-112)],'#E5283C');p.ci(0,-10,26,'#2A4DA0');p.ci(0,-10,17,'#8CD8FF');p.poly([(-24,76),(24,76),(0,124)],'#FFB020')
def gift(p,f='#E5283C',r='#FFD60A'): p.rr(-80,-50,160,130,12,f);p.rr(-92,-68,184,44,10,f);p.rr(-15,-68,30,148,0,r);p.el(-34,-86,34,20,r);p.el(34,-86,34,20,r);p.ci(0,-80,14,r)
def tree(p,t):
    p.rr(-20,150,40,70,6,'#7A4A24')
    for i,w in enumerate((80,115,150)): p.poly([(0,-190+i*95),(-w,-30+i*95),(w,-30+i*95)],('#2EB872','#27A566','#209056')[i])
    for i,(x,y) in enumerate(((-20,-70),(28,-40),(-50,40),(40,30),(0,75),(-85,130),(75,128),(-10,140))): p.ci(x,y,11,('#FFD60A','#FF5C8A','#4CC3FF')[(i+int(t*3))%3])
    p.poly([(math.sin(i*math.pi/5)*(38 if i%2==0 else 16),-200-math.cos(i*math.pi/5)*(38 if i%2==0 else 16)) for i in range(10)],'#FFD60A')
def snow(p,t):
    r=random.Random(8)
    for i in range(40): p.ci((r.random()*W+30*math.sin(t+i))%W,(r.random()*H+t*90*(1+r.random()))%H,r.choice([4,6,8]),'#FFFFFF',.7)
def shop(p,t,wall,shelf,flo,dark=False):
    p.rr(60,560,960,960,30,wall)
    for i in range(10): p.rr(60+i*96,520,96,92,24,'#E5283C' if i%2 else '#FFFFFF')
    for y in(850,1110): p.rr(80,y,920,22,8,shelf)
    for i,(x,y,d,s) in enumerate(((170,762,bear,.75),(400,770,lambda q:gift(q,'#4CC3FF','#FFFFFF'),.85),(690,765,cubes,.8),(900,755,rocket,.75),(160,1030,car,.8),(920,1026,lambda q:gift(q,'#7B5BD6'),.85))): p.grp(x,y,s,lambda:d(p),.03*math.sin(t*2+i))
    p.rr(-20,1500,W+40,460,0,flo);p.rr(-20,1500,W+40,22,0,'#FFFFFF',.25)
def s1(p,t,d):
    p.bg('#B3203A','#6D0F2C');snow(p,t);shop(p,t,'#FFE9CF','#C98A4B','#8A4A2B')
    person(p,540,1200,.98,'shock',t,N,arms=[((-215,400),(-150,215)),((215,400),(150,215))]);p.rr(-20,1500,W+40,460,0,'#8A4A2B')
    B=[(330,590),(750,700),(330,810),(800,900),(235,1010),(850,1030),(225,1385),(855,1420)]
    for i,(x,y) in enumerate(B): bubble(p,x,y,k(t,-.25+i*.3 if i<3 else .5+(i-2)*.32,.35),'Neçəyədir?',None,('#E54B73','#4C7DFF','#FFB020')[i%3],w=410,z=42)
    n=1+int(39*ez(t/(d*.8)));q=1+.05*abs(math.sin(t*9))*(n<40);pill(p,540,1590,q,f'{n} mesaj','#FFD60A','#15172B',460,130,68)
def s2(p,t,d):
    p.bg('#8393B8','#4C5A80');shop(p,t,'#E3E7F2','#8D93AC','#565F7E');u=t/d
    off=max(0,(u-.72)/.28)**2*620
    person(p,275,1130,.88,'worry',t,N,arms=[((-215,420),(-60,400)),((215,420),(70,400))],look=0)
    p.rr(-20,1500,W+40,460,0,'#565F7E');p.grp(275,1475,1,lambda:(p.rr(-62,-105,124,200,22,'#0B0E1C'),p.rr(-50,-92,100,174,14,'#BFE3FF')))
    for i in range(3): p.ci(243+i*32,1470-7*abs(math.sin(t*7+i)),9,'#2A4DA0')
    person(p,790+off,1130,.8,'calm' if u<.38 else 'angry',t,A,look=-1);person(p,640+off,1420,.5,'worry',t,C,look=-1)
    p.rr(-20,1620,W+40,340,0,'#475070')
    pill(p,540,535,k(t,.1),'ƏVVƏL','#E5283C',w=330,h=96,z=52)
    if u<.42: bubble(p,740,760,k(t,.7),'Burada kimsə var?',None,None,w=560,tail=60,z=44)
    elif off<30: bubble(p,735,760,k(t,d*.43),'Gedək, başqa yerə...',None,None,'#FFE1E4',w=600,tail=60,z=44,ink='#B3203A')
    pill(p,540,1660,k(t,d*.6),'Müştəri getdi','#0B0F22','#FF7C88',620,120,58)
def s3(p,t,d):
    p.bg('#17A398','#0B5C66');snow(p,t);pill(p,540,535,k(t,.1),'SONRA','#2EDC7C','#0B2A1A',330,96,52)
    p.grp(125,1590,.78,lambda:tree(p,t));p.grp(965,1650,1.1,lambda:gift(p))
    phone(p,540,1130,1.0,'Oyuncaq mağazası','#E5283C',[('Ayıcıq','18 AZN',lambda:p.grp(0,0,.72,lambda:bear(p))),('Maşın','12 AZN',lambda:car(p)),('Kubiklər','15 AZN',lambda:cubes(p)),('Raket','20 AZN',lambda:p.grp(0,-4,.8,lambda:rocket(p)))],t,'sizin adınız.az',tap=d*.72)
def s4(p,t,d):
    p.bg('#FFC75F','#FF9671');shop(p,t,'#FFF4DE','#C98A4B','#A85B33');h=ez((t-.4)/.6)
    person(p,310,1150,.92,'happy',t,N,arms=[((215,400),(300,330))]);person(p,800,1190,.8,'happy',t,A,look=-1);p.rr(-20,1500,W+40,460,0,'#A85B33')
    p.grp(560+20*h,1400-14*abs(math.sin(t*4)),1.15*k(t,.3),lambda:gift(p,'#E5283C','#FFFFFF'));person(p,880,1560,.5,'happy',t,C);p.rr(-20,1730,W+40,250,0,'#8A4625')
    confetti(p,t-1.7,540,1150)
    bubble(p,540,590,k(t,.7),'Yeni sifariş: Ayıcıq','WhatsApp · saytdan · 18 AZN','#25C866','#E2FBEA',760)
    bubble(p,540,745,k(t,1.5),'Yeni sifariş: Raket','WhatsApp · saytdan · 20 AZN','#25C866','#E2FBEA',760)
def deco(p,t):
    for i,f in enumerate((bear,car,lambda q:gift(q),cubes,rocket)): p.grp(140+i*200,1520-20*abs(math.sin(t*3+i*.8)),k(t,.9+i*.12)*.85,lambda:f(p))
S=[(4.2,'Gündə 40 dəfə:\n«Neçəyədir?»',s1),(5.4,'Cavab yazır,\nmağazada isə gözləyirlər',s2),(5.2,'İndi qiymətlər\nsaytda yazılıb',s3),(4.8,'Baxır, seçir,\nsifariş göndərir',s4),(5,'Qiymətləriniz\nsaytda görünsün',ku.endcard('#C2224A','#4A0D3A',deco))]
if __name__=='__main__': ku.build(S,sys.argv[1],'Nümunə hekayə',hits=(15.5,16.3),shots=sys.argv[2] if len(sys.argv)>2 else None,key=0,bpm=116,seed=1)
