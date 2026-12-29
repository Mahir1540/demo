# Demo (G): flower shop site. Florist sends photos one by one; the site shows every bouquet
import ku,math,random,sys
from ku import person,bubble,pill,confetti,k,ez,W,H
N=dict(skin='#EDB98F',hair='#B9BECB',style='short',top='#D6336C',apron='#FFF4E0',pocket='#F7B7CC',iris='#3B6FB5',neck='#CF9468',brow='#8A90A0')
RED,PNK,WHT,YEL=('#E0263C','#A5122A'),('#FF86B3','#D94F86'),('#FFFFFF','#D9C9D2'),('#FFCF33','#E09A12')
def rose(p,x,y,r,co):
    p.ci(x,y,r,co[1])
    for i in range(5): a=i*math.tau/5+.3;p.ci(x+math.cos(a)*r*.42,y+math.sin(a)*r*.42,r*.6,co[0])
    p.arc(x,y,r*.48,.4,4.6,co[1],r*.1);p.arc(x,y,r*.22,2.6,7,co[1],r*.1)
def tulip(p,x,y,r,co):
    p.path([(x-r*.8,y-r*.7),(x-r*1.0,y+r*.9,x+r*1.0,y+r*.9,x+r*.8,y-r*.7),(x+r*.4,y-r*.2),(x,y-r),(x-r*.4,y-r*.2)],co[0]);p.path([(x,y-r),(x+r*.55,y,x+r*.35,y+r*.6,x,y+r*.65),(x-r*.35,y+r*.6,x-r*.55,y,x,y-r)],co[1],.35)
def daisy(p,x,y,r,co=WHT,mid='#FFB81C'):
    for i in range(10): a=i*math.tau/10;p.ci(x+math.cos(a)*r*.68,y+math.sin(a)*r*.68,r*.3,co[0] if i%2 else co[1] if co!=WHT else '#F1ECF7')
    p.ci(x,y,r*.42,mid)
def bouquet(p,fl,co,paper='#F7D9B8',rib='#D6336C'):
    for a in(-.9,-.45,0,.45,.9): p.el(math.sin(a)*105,-62-math.cos(a)*62,26,48,'#2E8B57')
    pts=[(-62,-88),(0,-118),(62,-88),(-88,-34),(-30,-52),(32,-52),(90,-34)]
    for x,y in pts: fl(p,x,y,37,co)
    p.path([(-122,-20),(-60,18,60,18,122,-20),(28,112),(62,165),(-62,165),(-28,112)],paper);p.path([(-122,-20),(-60,18,-20,18,0,10),(-28,112)],'#000000',.07)
    p.rr(-36,98,72,24,10,rib);p.ci(-24,132,13,rib);p.ci(24,132,13,rib)
def box(p,co=PNK):
    for i,x in enumerate((-66,0,66)): rose(p,x,-46,38,co)
    for x in(-34,34): rose(p,x,-78,38,co)
    p.rr(-108,-26,216,150,18,'#2B2F4A');p.rr(-116,-36,232,36,12,'#3D4368');p.rr(-14,-36,28,160,3,'#FFD60A')
def pot(p):
    p.ln([(0,60),(0,-60)],'#2E8B57',12);p.el(-34,20,36,15,'#2E8B57');p.el(34,0,36,15,'#2E8B57')
    for i in range(14): a=i*math.tau/14;p.el(math.cos(a)*62,-75+math.sin(a)*62,22,22,'#FFC21A')
    p.ci(0,-75,42,'#6B3E1E');p.poly([(-62,60),(62,60),(46,150),(-46,150)],'#D9703F');p.rr(-70,48,140,28,8,'#EB8450')
def florist(p,x,y,s,m,t,**a):
    q=y+7*math.sin(t*2.3+x);p.ci(x,q-235*s,88*s,N['hair']);p.arc(x,q-235*s,48*s,.5,4.5,'#949BAD',9*s)
    person(p,x,y,s,m,t,N,**a)
    for i in(-1,1): p.ci(x+i*192*s,q+66*s,15*s,'#FFD60A')
def petals(p,t,cs,n=22,a=.55):
    r=random.Random(11)
    for i in range(n): v=r.uniform(50,130);x=(r.random()*W+50*math.sin(t+i))%W;y=(r.random()*H+t*v)%H;p.grp(x,y,1,lambda:p.el(0,0,17,10,cs[i%len(cs)],a),t+i)
def photo(p,x,y,s,r,fn,bg):
    p.grp(x,y,s,lambda:(p.rr(-134,-150,280,330,16,'#000000',.18),p.rr(-140,-160,280,330,16,'#FFFFFF'),p.rr(-122,-142,244,250,8,bg),p.grp(0,-20,.72,fn)),r)
SETS=[(lambda p:bouquet(p,rose,RED),'#FFE1E6'),(lambda p:bouquet(p,tulip,YEL,'#CDE8FF','#3B6FB5'),'#FFF6D2'),(lambda p:box(p),'#E6E2FF'),(lambda p:bouquet(p,daisy,WHT,'#BDE5C8','#2E8B57'),'#D8F0FF'),(pot,'#FFEBD6'),(lambda p:bouquet(p,rose,PNK,'#FFFFFF'),'#DDF5E4')]
def s1(p,t,d):
    p.bg('#1FA971','#0B5C48');petals(p,t,('#FF86B3','#FFFFFF','#FFCF33'))
    florist(p,430+7*math.sin(t*31)*max(0,1-t),1125,1.33+.05*math.sin(t*5),'shock',t,look=math.sin(t*6));p.rr(-20,1720,W+40,220,0,'#07382F')
    # photos fly out one after another
    for i in range(6):
        u=(t*.95+.62+i/6)%1;f,b=SETS[i];x=180+i*150-40*math.sin(u*3);y=1960-ez(u*1.25)*(420+90*(i%2))
        photo(p,x,y,.74*min(1,(1-u)*9),.12*math.sin(i*2+t*3),lambda:f(p),b)
    n=min(20,14+int(t*6))
    def bd():
        for j in range(2): u=(t*.9+j*.5)%1;p.ci(0,0,150+80*u,'#FFD60A',.35*(1-u))
        p.ci(5,12,152,'#000000',.2);p.ci(0,0,152,'#FFFFFF');p.ci(0,0,137,'#FF2D46');p.tx(str(n),0,-18,146,'#FFFFFF');p.tx('şəkil',0,74,46,'#FFFFFF')
    p.grp(880,790,1+.05*abs(math.sin(t*7)),bd,.07*math.sin(t*17))
    bubble(p,350,608,k(t,-.5),'«Bəs qırmızısı?»',None,'#4C7DFF',w=590,z=40)
    bubble(p,330,1590,k(t,.45,.3),'«Bəs ağı?»',None,'#2EB872',w=500,z=42);bubble(p,690,1715,k(t,1.0,.3),'«Daha ucuzu var?»',None,'#FFB020',w=640,z=42);ku.tag(p,'Nümunə')
def shell(p,x,y,s,fn,colr='#D6336C',title='Gül mağazası'):
    c=p.c;c.save();c.translate(x,y);c.scale(s,s)
    p.rr(-322,-522,660,1080,80,'#000000',.2);p.rr(-330,-535,660,1080,80,'#0B0E1C');p.rr(-302,-507,604,1024,56,'#FFFFFF')
    c.save();c.new_path();c.rectangle(-302,-300,604,770);c.clip();fn();c.restore()
    p.rr(-80,-492,160,30,15,'#0B0E1C');p.rr(-270,-446,540,48,24,'#EEF1F6');p.tx('sizin adınız.az',0,-422,25,'#667088',mw=460)
    p.rr(-280,-384,560,80,24,colr);p.tx(title,0,-344,42,'#FFFFFF',mw=500);c.restore()
def finger(p,x,y,tap=0):
    if tap>0: p.arc(x,y,34+110*tap,0,7,'#25C866',10*(1-tap)+1)
    p.rr(x-30,y,60,210,30,'#D99C76');p.rr(x-20,y+8,40,42,17,'#FFE3CB')
IT=[('Qızılgül','35 AZN',0),('Lalə','25 AZN',1),('Qutuda gül','45 AZN',2),('Çobanyastığı','20 AZN',3),('Günəbaxan','15 AZN',4),('Çəhrayı buket','40 AZN',5)]
def s2(p,t,d):
    p.bg('#C9B6FF','#8E6FE8');petals(p,t,('#FFFFFF','#FFCF33','#FF86B3'),a=.75)
    sc=330*ez((t-2.0)/1.3)
    def body():
        for i,(n,pr,j) in enumerate(IT):
            cx=-142+284*(i%2);cy=-110+350*(i//2)-sc
            def card(): p.rr(-132,-165,264,336,26,'#F1F4F9');p.rr(-118,-151,236,204,18,SETS[j][1]);p.grp(0,-50,.66,lambda:SETS[j][0](p));p.tx(n,0,88,31,'#161A2C',mw=240);p.tx(pr,0,134,36,'#D6336C')
            p.at(cx,cy,k(t,.05+i*.13),card)
    shell(p,540,1120,1.08,body)
    if 1.5<t<3.6: u=ez((t-2.0)/1.3);a=ez((t-1.5)/.4);finger(p,800+200*(1-a),1420-330*u)
    pill(p,540,1735,k(t,3.3),'Hamısı qiyməti ilə','#FFD60A','#15172B',w=640,h=108,z=50);ku.tag(p,'Nümunə')
CO=[('Qırmızı',RED),('Çəhrayı',PNK),('Ağ',WHT),('Sarı',YEL)]
def s3(p,t,d):
    p.bg('#5CC8F5','#1E7FC2');petals(p,t,('#FFFFFF','#FFCF33'),a=.6)
    TP=[1.0,1.9,2.8];sel=sum(t>=q for q in TP);last=3.9;b=max([0]+[1-(t-q)/.35 for q in TP if q<=t<q+.35])
    def body():
        p.rr(-270,-285,540,400,30,'#FFF0F4' if sel!=2 else '#DDEBFF');p.grp(0,-95,1.12+.08*b,lambda:bouquet(p,rose,CO[sel][1],'#F7D9B8'),.03*math.sin(t*3))
        p.tx('Qızılgül buketi',-262,152,38,'#161A2C',al='l',mw=330);p.tx('35 AZN',118,152,42,'#D6336C',al='l',mw=150)
        p.tx('Rəng: '+CO[sel][0],-262,208,32,'#667088',al='l')
        for i,(n,co) in enumerate(CO):
            x=-215+143*i
            if i==sel: p.ci(x,280,49,'#161A2C');p.ci(x,280,43,'#FFFFFF')
            p.ci(x,280,37,co[1]);p.ci(x,280,34,co[0])
        q=1-.08*max(0,1-abs(t-last)/.2);p.at(0,400,q*(1+.015*math.sin(t*6)),lambda:(p.rr(-262,-54,524,108,54,'#25C866'),p.tx('WhatsApp-da sifariş',0,0,40,'#FFFFFF',mw=460)))
    shell(p,540,1120,1.08,body)
    # finger path: colour dots, then the order button
    g=lambda x,y:(540+x*1.08,1120+y*1.08);K=[(0,g(330,520))]+[(q,g(-215+143*(i+1),296)) for i,q in enumerate(TP)]+[(last,g(150,412))]
    X,Y=K[-1][1]
    for (a,A),(b2,B) in zip(K,K[1:]):
        if a<=t<b2: u=ez((t-a-.35*(a>0))/(b2-a-.35*(a>0)));X=A[0]+(B[0]-A[0])*u;Y=A[1]+(B[1]-A[1])*u;break
    w=[(t-q)/.45 for q in TP+[last] if q<=t<q+.45];finger(p,X,Y,w[0] if w else 0);ku.tag(p,'Nümunə')
def s4(p,t,d):
    p.bg('#FFC27A','#F2784B');petals(p,t,('#FFFFFF','#FF86B3'),a=.7)
    p.rr(0,990,W,18,0,'#B5512E')
    for i in range(6): p.grp(90+i*180,905,.5,lambda:SETS[i][0](p))
    florist(p,540,1310,.92,'happy',t,arms=[((-215,420),(-250,180+14*math.sin(t*8))),((215,420),(250,180-14*math.sin(t*8)))])
    p.rr(-20,1640,W+40,320,0,'#8E3B22');p.rr(-20,1640,W+40,26,0,'#B5512E');confetti(p,t-.5,540,1050,4)
    def m():
        p.rr(-426,-118,860,250,40,'#000000',.16);p.rr(-430,-128,860,250,40,'#DDFBE8');p.ci(-350,-60,36,'#25C866');p.ln([(-365,-60),(-354,-47),(-334,-73)],'#FFFFFF',9)
        p.tx('Yeni sifariş',-292,-60,46,'#0B3A20',al='l');p.tx('Qızılgül buketi, sarı: 35 AZN',-388,14,40,'#161A2C',al='l',mw=780);p.tx('Çatdırılma: sabah, 14:00',-388,76,36,'#4A5568',al='l',mw=780)
    p.at(540,680,k(t,.15)*(1+.01*math.sin(t*5)),m)
    pill(p,540,1735,k(t,1.5),'Əlavə sual yoxdur','#FFD60A','#15172B',w=640,h=108,z=50);ku.tag(p,'Nümunə')
def deco(p,t):
    for i in range(5): p.grp(130+i*205,1440-22*abs(math.sin(t*3+i*.8)),k(t,.9+i*.12)*.72,lambda:SETS[(0,1,2,3,5)[i]][0](p))
fast=lambda fn,q:(lambda p,t,d:fn(p,t*q,d*q))
S=[(2.8,'«Başqa buket var?»\n20-ci şəkli göndərirsiniz',s1),(3.5,'Saytda bütün buketlər\nbir səhifədədir',fast(s2,1.4)),(3.9,'Müştəri rəngi\nözü seçir',fast(s3,1.35)),(3.2,'Sifariş WhatsApp-a\nhazır gəlir',fast(s4,1.3)),(3.8,'Sizin mağazanızın saytı\nnecə görünər?',ku.endcard2('#7A1F5C','#2A0E3D','G',deco))]
if __name__=='__main__': ku.build(S,sys.argv[1],None,hits=(.1,.45,1.0,3.0,7.04,7.7,8.4,9.2,10.4),wipe='#FFFFFF',shots=sys.argv[2] if len(sys.argv)>2 else None,times=(.01,.45,.95),key=4,bpm=128,seed=6)
