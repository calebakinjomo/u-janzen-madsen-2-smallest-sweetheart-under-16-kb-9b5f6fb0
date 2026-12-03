import glob,json,re
f=re.findall
P=r'[^\W_]+'
p=glob.glob('/input/*.in')[0]
d=json.load(open(p))
a=d['message']
s={w.lower()for w in f(P,a)if len(w)>2}
r=[]
for h in d['history']:
 if h[0]=='u':
  w=f(P,h[6:])
  if s&{x.lower()for x in w}:r+=[x for x in w if x[0].isupper()and x!='I']
m={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}[d['mood']]
n=[w for w in f(P,a)if w[0].isupper()and w!='I']
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'reply':d['name']+', '+m+'! '+' '.join(r)+' tell me more about it','remember':[' '.join(n)]if n else[]}))
