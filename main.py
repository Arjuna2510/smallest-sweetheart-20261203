import json,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[x for x in W(s)if x!='I'and x[0].isupper()]
f=[x for x in os.listdir('/input')if x.endswith('.in')][0]
c=json.load(open('/input/'+f,encoding='utf-8'))
m=c['message'];h=c['history']
g={x.lower()for x in W(m)if len(x)>2}
u=[x[6:]for x in h if x[:6]=='user: ']
v=[x[11:]for x in h if x[:11]=='companion: ']
r=list(dict.fromkeys(n for l in u if any(2<len(x)and x.lower()in g for x in W(l))for n in N(l)))
n=c['name']
M='yay sorry rest breathe vent thrilling company game'.split()['happy sad tired anxious angry excited lonely bored'.split().index(c['mood'])]
p=f"{n}, {M}!"
if r:p+=' I remember '+' and '.join(r)+'.'
if len(p)>400:p=f"{n}, {M}! "+' '.join(r)
if v:
 L=[x.lower()for x in W(v[-1])]
 while[x.lower()for x in W(p)]==L:p+=' again'
e=[];t=''
for n in N(m):
 if t and len(t)+1+len(n)>100:e+=[t];t=n
 else:t=t+' '+n if t else n
if t:e+=[t]
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-2]+'out','w').write(json.dumps({'reply':p,'remember':e[:10]})+'\n')
