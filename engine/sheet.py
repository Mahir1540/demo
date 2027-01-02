import sys,os;sys.path[:0]=['.','..'];import scenes,kit,cairo,story
from film import P,W,H
def go(ids,qs,out,k=.3,cols=None):
    sc=kit.plan('en');sf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(sf);p=P(c);EX=story.EXTRA
    fr=[(i,q) for i,s in enumerate(sc) if s[0] in ids for q in qs];cols=cols or len(qs);w,h=int(W*k),int(H*k);rows=-(-len(fr)//cols)
    O=cairo.ImageSurface(cairo.FORMAT_RGB24,w*cols,h*rows);oc=cairo.Context(O)
    for n,(i,q) in enumerate(fr):
        id,hd,nn,d,a=sc[i];t=d*q;hd,ht=kit.head_at(hd,t,d);c.identity_matrix();c.save();scenes.scene(p,id,t,d,'en');c.restore();c.identity_matrix();kit.headline(p,hd,ht,i==0);kit.caption(p,nn,t-.12,len(a)/48000);p.rr(150,1590,780,44,20,'#05070F',.35);p.tx(scenes.SRC['en'],540,1612,24,'#FFFFFF',False,a=.85,mw=750)
        oc.save();oc.translate(n%cols*w,n//cols*h);oc.scale(k,k);oc.set_source_surface(sf);oc.paint();oc.restore()
    O.write_to_png(out)
go(sys.argv[1].split(','),[float(x) for x in sys.argv[2].split(',')],sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else .3)
