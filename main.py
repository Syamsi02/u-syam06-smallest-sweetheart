import json,glob,os,re
def W(s):return re.findall(r'[^\W_]+',s)
def A(L):
 e=[]
 for s in L:
  for w in W(s):
   if w!='I' and w[0].isupper() and w not in e:e.append(w)
 return e
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
f=glob.glob('/input/*.in')[0]
c=json.load(open(f));o='/output/'+f[7:-3]+'.out'
n=c['name'];m=c['mood'];h=c['history'];s=c['message']
mw=set(w.lower() for w in W(s) if len(w)>=3)
U=[x[6:] for x in h if x.startswith('user: ')]
B=[u for u in U if any(len(w)>=3 and w.lower() in mw for w in W(u))]
R=A(B)
r=n+', '+M[m]+'! '+('i remember '+' and '.join(R)+'. ' if R else '')+'tell me more.'
os.makedirs('/output',exist_ok=True)
open(o,'w').write(json.dumps({'reply':r,'remember':A([s])})+'\n')
