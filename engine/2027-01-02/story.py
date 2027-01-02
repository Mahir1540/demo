# Man overboard from a cruise ship, Gulf of Mexico, 23-24 November 2022 (English only)
LANGS=('en',)
def s(id,h,n): return (id,{'en':h},{'en':n})
S=[
s('hook','0 PEOPLE\nknow he is here',"He wakes up alone in the open ocean. And nobody knows he's there."),
s('strip','No life jacket.\nNo phone|.5:His clothes\npull him down|.74:So he strips\nthem off',"No life jacket. No phone. No ship in sight. His clothes drag him down, so he strips them off."),
s('sink','If he stops,\nhe sinks',"But he can't float. If he stops moving, he sinks."),
s('back','Hours earlier:\na family cruise|.42:11 p.m.\nThe bathroom|.68:What happened?\nHe has no idea',"Hours earlier, he was on a family cruise. At 11~PM, he left for the bathroom. The rest, he can't remember."),
s('jelly','Something\nis under him|.48:Stung.\nAgain and again',"Now, jellyfish swarm him. They sting his arms, his legs, his neck."),
s('fin','Then,\na fin|.5:One\nkick|.78:It never\ncame back',"Suddenly, a fin. It comes straight at him. He kicks. It's gone."),
s('noon','Noon.\nFinally reported|.41:The ship\nturns back|.69:Can you\nspot him?',"Noon. He is finally reported missing. The ship turns back. But the ocean is huge."),
s('stick','Nothing to eat.\nOnly this',"Nothing to eat. So he chews on a floating stick, just to taste something besides salt."),
s('lights','Almost a day\nin the water|.36:Cold.\nAnd shivering|.62:Then,\nlights',"The sun goes down. He's shivering. Then, lights. A ship!"),
s('swim','His last\nburst of energy',"He swims at it with everything he has left, waving his socks in the air."),
s('heli','Help\nis here!|.7:But they\ncan\'t find him',"A helicopter comes. It circles once. Twice. It can't find him."),
s('got','Then,\nthree words',"Then, he hears three words. We got him."),
s('end','The first thing\nhe says|.53:The rescuer\'s\nanswer|.76:Almost 20 hours\nin the ocean',"After almost 20~hours, he tells the rescuer: I don't have any clothes on. The answer? That's fine."),
]
SAY={('en','back'):"Hours earlier, he was on a family cruise. At eleven p.m., he left for the bathroom. The rest, he can't remember.",
('en','end'):"After almost twenty hours, he tells the rescuer: I don't have any clothes on. The answer? That's fine."}
EXTRA={k:-.2 for k in('strip','sink','back','jelly','noon','stick','lights','swim')}
EXTRA.update(hook=-.1,fin=-.1,heli=.25,got=.1,end=.5)
