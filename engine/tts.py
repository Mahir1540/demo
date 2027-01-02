# run from the story folder: python3 ../tts.py [lang:id ...]   (redo only the named lines)
import sys,os; sys.path[:0]=[os.getcwd(),os.path.dirname(os.path.abspath(__file__))]
import voice,story,pickle
o=pickle.load(open('v.pkl','rb')) if os.path.exists('v.pkl') else {}
only=sys.argv[1:]
for l in getattr(story,'LANGS',('en','tr')):
    for id,h,n in story.S:
        if only and f'{l}:{id}' not in only: continue
        x=voice.say(getattr(story,'SAY',{}).get((l,id),n[l]).replace('~',' '),l); o[l,id]=x; print(l,id,round(len(x)/48000,1),'|',voice.hear(x,l),flush=True)
pickle.dump(o,open('v.pkl','wb'))
