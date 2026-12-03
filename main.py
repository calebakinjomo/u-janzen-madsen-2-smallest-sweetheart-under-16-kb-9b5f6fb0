import glob,json,re
f=re.findall
P=r'[^\W_]+'
p=glob.glob('/input/*.in')[0]
d=json.load(open(p))
w=f(P,d['message'])
s={x.lower()for x in w if len(x)>2}
n=[x for x in w if x[0].isupper()and x!='I']
r=[]
for h in d['history']:
 if h[0]=='u':
  w=f(P,h[6:])
  if s&{x.lower()for x in w}:r+=[x for x in w if x[0].isupper()and x!='I']
m=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))[d['mood']]
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'reply':d['name']+', '+m+'! '+' '.join(r)+' tell me more','remember':[' '.join(n)][:len(n)]}))