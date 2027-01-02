# Process (G): the 3 things a shop owner gives for a site. Ceramics shop, bearded potter
import ku,math,random,sys
from ku import person,bubble,pill,confetti,k,ez,W,H
R=dict(skin='#F4C9A4',hair='#A8481E',style='short',beard=1,top='#2D6E7E',apron='#F3B562',pocket='#FFFFFF',iris='#3E7B4F',neck='#D99C76',brow='#8A3714')
def potter(p,x,y,s,m,t,**a): person(p,x,y,s,m,t,R,**a)
def cup(p,f='#2A9D8F'):
    p.arc(70,10,38,-1.3,1.6,f,17);p.path([(-78,-62),(-74,40,-60,80,-20,82),(20,82),(60,80,74,40,78,-62)],f);p.el(0,-62,78,18,'#FFF1DC');p.el(0,-60,62,12,'#7A4A2B')
    for i in(-1,0,1): p.ci(i*38,10,11,'#FFF1DC')
def vase(p,f='#E76F51'):
    for a,c in((-.45,'#FFD60A'),(0,'#FF86B3'),(.45,'#FFD60A')): p.ln([(0,-50),(math.sin(a)*95,-110)],'#2E8B57',8);p.ci(math.sin(a)*95,-116,20,c);p.ci(math.sin(a)*95,-116,8,'#FFFFFF')
    p.path([(-34,-62),(-30,-30,-84,-10,-78,38),(-70,90,-40,100,0,100),(40,100,70,90,78,38),(84,-10,30,-30,34,-62)],f);p.rr(-42,-72,84,20,10,'#FFF1DC')
    p.ln([(-66,24),(-33,46),(0,24),(33,46),(66,24)],'#FFF1DC',10)
def plate(p,f='#4C7DFF'):
    p.ci(0,8,98,'#FFF7EA');p.arc(0,8,84,0,7,f,14);p.arc(0,8,48,0,7,f,5)
    for i in range(6): a=i*math.tau/6;p.el(math.cos(a)*25,8+math.sin(a)*25,14,14,f)
    p.ci(0,8,11,'#FFB020')
def teapot(p,f='#8E5BD0'):
    p.arc(82,8,36,-1.5,1.5,f,16);p.path([(-60,-10),(-100,-10,-96,-50,-122,-58),(-104,-74),(-70,-70,-70,-40,-50,-40)],f);p.el(0,20,84,66,f);p.el(0,-38,46,15,'#FFF1DC');p.ci(0,-62,15,f);p.rr(-46,76,92,16,8,'#FFF1DC')
    for i in(-1,0,1): p.ci(i*40,20,13,'#FFD60A');p.ci(i*40,20,5,f)
IT=[('Fincan','12 AZN',cup,'#DDF5EF'),('Vaza','30 AZN',vase,'#FFE4DB'),('Boşqab','18 AZN',plate,'#E1E9FF'),('Çaydan','40 AZN',teapot,'#EEE3FF')]
def photo(p,i,s=1):
    n,_,fn,b=IT[i];p.grp(0,0,s,lambda:(p.rr(-132,-148,280,320,16,'#000000',.16),p.rr(-140,-160,280,320,16,'#FFFFFF'),p.rr(-122,-142,244,244,8,b),p.grp(0,-16,.86,lambda:fn(p))))
def ptag(p,i,f):
    n,pr,_,_=IT[i];p.poly([(-160,0),(-110,-66),(170,-66),(170,66),(-110,66)],'#000000',.0);p.path([(-175,0),(-120,-70),(160,-70),(180,-70,180,-70,180,-50),(180,50),(180,70,180,70,160,70),(-120,70)],f);p.ci(-122,0,15,'#FFFFFF')
    p.tx(n,38,-24,40,'#161A2C',mw=220);p.tx(pr,38,27,46,'#161A2C',mw=220)
def chat(p,r=100):
    p.ci(0,0,r,'#25C866');p.ci(0,-4*r/100,r*.6,'#FFFFFF');p.poly([(-r*.5,r*.2),(-r*.62,r*.66),(-r*.1,r*.5)],'#FFFFFF')
    for i in(-1,0,1): p.ci(i*r*.28,-4*r/100,r*.09,'#25C866')
def crate(p,x,y,s,n,f,fd,t,inside=None,glow=0,ok=False):
    """open box, inside() is drawn behind the front wall"""
    def d():
        if glow>0: p.ci(0,0,255,'#FFE98A',.35*glow);p.ci(0,0,205,'#FFF6C9',.4*glow)
        p.poly([(-150,-90),(150,-90),(180,-30),(-180,-30)],fd)
        if inside: inside()
        p.poly([(-180,-30),(-245,-95),(-225,-115),(-150,-60)],f);p.poly([(180,-30),(245,-95),(225,-115),(150,-60)],f)
        p.rr(-182,-34,364,225,18,f);p.rr(-182,-34,364,30,10,'#FFFFFF',.22)
        p.ci(0,90,70,'#FFFFFF');p.tx(n,0,90,92,fd)
        if ok: p.grp(168,120,ok,lambda:(p.ci(0,0,52,'#FFFFFF'),p.ci(0,0,44,'#25C866'),p.ln([(-20,0),(-5,16),(22,-16)],'#FFFFFF',12)))
    p.grp(x,y,s,d)
BX=[('1','#FF7A59','#B8432A'),('2','#FFC233','#B87F0A'),('3','#35C77F','#157A49')]
def dust(p,t,c='#FFFFFF',n=24,a=.35):
    r=random.Random(4)
    for i in range(n): p.ci((r.random()*W+30*math.sin(t+i))%W,(r.random()*H-t*r.uniform(30,90))%H,r.choice([5,8,12]),c,a)
def s1(p,t,d):
    p.bg('#7B4BE0','#36157F');dust(p,t)
    potter(p,540+6*math.sin(t*26)*max(0,1-t),985,1.3+.04*math.sin(t*5),'shock' if t<1.7 else 'happy',t,look=1.8*math.sin(t*5))
    p.rr(-20,1450,W+40,520,0,'#2A0F66');p.rr(-20,1450,W+40,24,0,'#54289F')
    for i,(n,f,fd) in enumerate(BX):
        g=k(t,.25+i*.45,.3);crate(p,195+i*345,1475-26*math.sin(min(1,g)*math.pi),.76*(1+.05*math.sin(t*6+i*2)*min(1,g)),n,f,fd,t,lambda:p.grp(0,-85-14*math.sin(t*5+i),.9,lambda:p.tx('?',0,0,150,'#FFFFFF')) ,min(1,g)*(.75+.25*math.sin(t*7+i)))
    def bd():
        for j in range(2): u=(t*.9+j*.5)%1;p.ci(0,0,140+80*u,'#FFD60A',.35*(1-u))
        p.ci(5,12,146,'#000000',.2);p.ci(0,0,146,'#FFFFFF');p.ci(0,0,131,'#FF2D46');p.tx('3',0,-18,170,'#FFFFFF');p.tx('şey',0,74,46,'#FFFFFF')
    p.grp(895,690,1+.06*abs(math.sin(t*7)),bd,.07*math.sin(t*17))
    bubble(p,330,600,k(t,-.4),'«Sayt çətin işdir?»',None,'#4C7DFF',w=590,z=42);ku.tag(p,'Nümunə')
def drop(p,t,n,fall,pos,sc=1,t0=.25,gap=.42,ho=620):
    for i in range(n):
        u=(t-t0-i*gap)/.38
        if u<=0: continue
        x,y,r=pos[i];b=min(1,u);p.grp(x,y-ho*(1-b*b)-(26*math.sin((u-1)*math.pi/.6) if 1<u<1.6 else 0),sc,lambda:fall(i),r+(1-b)*1.2*(1 if i%2 else -1))
def s2(p,t,d):
    p.bg('#FFB199','#F26B4E');dust(p,t)
    p.rr(-20,1560,W+40,400,0,'#9E3520');p.rr(-20,1560,W+40,24,0,'#C2492F')
    def ins(): drop(p,t,4,lambda i:photo(p,i),[(-115,-95,-.22),(112,-100,.2),(-45,-190,-.07),(62,-215,.1)],.62)
    crate(p,540,1260,1.75,*BX[0],t,ins,.5,ok=k(t,2.1))
    for i in range(4):
        u=(t-.25-i*.42)/.3
        if 0<u<1: p.rr(0,0,W,H,0,'#FFFFFF',.28*(1-u))
    ku.tag(p,'Nümunə')
def s3(p,t,d):
    p.bg('#57C7F7','#1C74C9');dust(p,t)
    p.rr(-20,1560,W+40,400,0,'#124A86');p.rr(-20,1560,W+40,24,0,'#1B5FA8')
    cs=('#FFFFFF','#FFE98A','#FFD3E0','#D5F7E2')
    def ins(): drop(p,t,4,lambda i:ptag(p,i,cs[i]),[(-95,-75,-.12),(100,-110,.1),(-70,-195,.06),(75,-255,-.08)],.68)
    crate(p,540,1260,1.75,*BX[1],t,ins,.5,ok=k(t,2.1));ku.tag(p,'Nümunə')
TH=('#2D6E7E','#D6336C','#E07A1F')
def site(p,x,y,s,t,colr,t0=.1):
    ku.phone(p,x,y,s,'Saxsı dükanı',colr,[(n,pr,(lambda f:lambda:p.grp(0,8,.76,lambda:f(p)))(fn)) for n,pr,fn,_ in IT],t,'sizin adınız.az',t0=t0)
def s4(p,t,d):
    p.bg('#9BE7BE','#1FA06A');dust(p,t)
    m=1.75
    if t<m+.45:
        u=ez(max(0,t-m)/.45)
        def ins(): drop(p,t,1,lambda i:chat(p,120),[(0,-130,0)],1,t0=.15)
        if u<1:
            crate(p,540,1240,1.35*(1-u),*BX[2],t,ins,.5)
            for i,x in((0,145),(1,935)):
                a=k(t,1.0+i*.15,.35);crate(p,x+(540-x)*u,1330-90*u,.55*(1-u)*min(a,1.05),*BX[i],t,ok=1)
        if t<m: pill(p,540,1690,k(t,.45),'Sifariş bura gələcək','#FFD60A','#15172B',w=720,h=112,z=50)
    if t>m+.15:
        q=t-m-.15;p.ci(540,1130,900*ez(q/.5),'#FFFFFF',max(0,.5-q));p.grp(540,1120,k(q,0),lambda:site(p,0,0,1.06,q,TH[0],.1));confetti(p,q-.2,540,1000,5)
    ku.tag(p,'Nümunə')
def s5(p,t,d):
    i=(t>1.0)+(t>2.1);p.bg(*(('#CFE8EE','#5FA9B8'),('#FFD0E0','#E0648F'),('#FFE3BF','#F0A04B'))[i]);dust(p,t)
    site(p,400,1110,.98,t+9,TH[i]);p.rr(0,0,1,1,0,'#FFFFFF',0)
    for q in(1.0,2.1):
        u=(t-q)/.5
        if 0<u<1: p.arc(400,780,100+520*u,0,7,'#FFFFFF',16*(1-u)+1)
    potter(p,880,1330,.72,'happy',t,arms=[((-215,420),(-270,200+16*math.sin(t*8)))],look=-1)
    for j,q in enumerate((1.0,2.1)): p.grp(870,800+j*150,k(t,q),lambda:(p.rr(-165,-62,330,124,40,'#0B0F22'),p.ci(-106,0,38,'#25C866'),p.ln([(-122,0),(-110,13),(-88,-13)],'#FFFFFF',10),p.tx(f'{j+1}-ci',-50,-24,42,'#FFFFFF',al='l'),p.tx('düzəliş',-50,24,42,'#FFD60A',al='l',mw=190)))
    ku.tag(p,'Nümunə')
def deco(p,t):
    for i in range(4): p.grp(160+i*253,1440-22*abs(math.sin(t*3+i*.8)),k(t,.9+i*.12)*.95,lambda:IT[i][2](p))
S=[(2.8,'Sayt üçün sizdən\nbu 3 şey lazımdır',s1),(3.0,'1. Məhsulların\nşəkilləri',s2),(3.0,'2. Adları və\nqiymətləri',s3),(4.3,'3. WhatsApp\nnömrəniz',s4),(3.3,'Hər paketdə\n2 düzəliş pulsuzdur',s5),(3.8,'Əvvəlcə nümunə\ngörmək istəyirsiniz?',ku.endcard2('#2D6E7E','#0E2A3A','G',deco))]
if __name__=='__main__': ku.build(S,sys.argv[1],None,hits=(.25,.7,1.15,3.4,3.85,4.3,4.7,6.4,6.85,7.3,7.7,9.3,10.8,14.1,15.2,17.0),wipe='#FFFFFF',shots=sys.argv[2] if len(sys.argv)>2 else None,times=(.03,.5,.95),key=2,bpm=120,seed=12)
