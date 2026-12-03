import json,os,re
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s) if w[:1].isupper() and w!='I']
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent thrilling company game'.split()))
i=os.listdir('/input')[0]
d=json.load(open('/input/'+i))
m={w.lower() for w in W(d['message']) if len(w)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: ' and any(len(w)>2 and w.lower() in m for w in W(h[6:])):
  r+=[w for w in N(h[6:]) if w not in r]
n=d['name']
s=f"{n}, {M[d['mood']]}! "+("thinking of "+" and ".join(r)+" with you, always." if r else "i'm here, always.")
e=[]
for w in N(d['message']):
 if e and len(e[-1])+1+len(w)<101:e[-1]+=' '+w
 else:e.append(w)
os.makedirs('/output',exist_ok=True)
p='/output/'+i[:-3]+'.out'
open(p,'w').write(json.dumps({'reply':s,'remember':e[:10]})+'\n')
os.chmod(p,0o644)
