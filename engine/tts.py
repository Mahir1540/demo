import voice,story,numpy as np,pickle
o={}
for l in('en','tr'):
    for id,h,n in story.S:
        x=voice.say(n[l],l); o[l,id]=x; print(l,id,round(len(x)/48000,1),'|',voice.hear(x,l),flush=True)
pickle.dump(o,open('v.pkl','wb'))
