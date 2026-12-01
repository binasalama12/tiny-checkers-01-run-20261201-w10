import os,json,urllib.request
B=12000
D=12
N=0
TT={}
K=[[None,None] for _ in range(20)]
class A(Exception):pass
def fr(i):return (i%4)*2+(i//4)%2,i//4
def ix(f,r):
 return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 else -1
def ds(p,s):
 return[(1,1),(1,-1),(-1,1),(-1,-1)] if p in(2,4) else[(1,1),(-1,1)] if s==1 else[(1,-1),(-1,-1)]
def caps(b,s):
 o=[]
 for i,p in enumerate(b):
  if(s==1 and p in(1,2))or(s==3 and p in(3,4)):
   f,r=fr(i);cap(b,s,i,p,f,r,[i],o)
 return o
def cap(b,s,i,p,f,r,pa,o):
 for a,c in ds(p,s):
  j=ix(f+a,r+c);k=ix(f+2*a,r+2*c)
  if j>=0 and k>=0 and b[k]==0 and b[j] and((s==1 and b[j]>2)or(s==3 and b[j]<3)):
   if(p==1 and r+2*c==7)or(p==3 and r+2*c==0):o.append(tuple(pa+[k]));continue
   n=b[:];n[i]=0;n[j]=0;n[k]=p;z=len(o);cap(n,s,k,p,f+2*a,r+2*c,pa+[k],o)
   if len(o)==z:o.append(tuple(pa+[k]))
def mv(b,s):
 c=caps(b,s)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if(s==1 and p in(1,2))or(s==3 and p in(3,4)):
   f,r=fr(i)
   for a,d in ds(p,s):
    k=ix(f+a,r+d)
    if k>=0 and b[k]==0:o.append((i,k))
 return o
def ap(b,m):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  fa,ra=fr(a);fc,rc=fr(c)
  if abs(ra-rc)==2:n[ix((fa+fc)//2,(ra+rc)//2)]=0
 f,r=fr(m[-1])
 n[m[-1]]=2 if p==1 and r==7 else 4 if p==3 and r==0 else p
 return n
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;f,r=fr(i);v=100 if p in(1,3) else 130
   if p==1:v+=5*r
   elif p==3:v+=5*(7-r)
   else:v+=3-abs(f-3)
   if(p==1 and r==0)or(p==3 and r==7):v-=4
   t+=v if p<3 else-v
 if t:t=t*(100+max(0,24-n)*3)//100
 return t if s==1 else-t
def cv(b,m):
 t=0
 for a,c in zip(m,m[1:]):
  fa,ra=fr(a);fc,rc=fr(c)
  if abs(ra-rc)==2:t+=130 if b[ix((fa+fc)//2,(ra+rc)//2)] in(2,4) else 100
 return t
def od(b,s,ms,tm,pl):
 def k(m):
  v=0
  if m==tm:v-=10000
  v-=cv(b,m)
  f,r=fr(m[-1])
  if(r==7 and b[m[0]]==1)or(r==0 and b[m[0]]==3):v-=500
  if m in K[pl]:v-=100
  return v
 return sorted(ms,key=k)
def qs(b,s,al,be):
 global N
 N+=1
 if N>B:raise A
 c=caps(b,s)
 if not c:return ev(b,s)
 v=-99999
 for m in od(b,s,c,None,0):
  v=max(v,-qs(ap(b,m),4-s, -be,-al));al=max(al,v)
  if al>=be:break
 return v
def sr(b,s,d,al,be,pl):
 global N
 N+=1
 if N>B:raise A
 if d==0:return qs(b,s,al,be),None
 k=(tuple(b),s,d);tm=TT.get(k,(0,None,0))[1]
 ms=mv(b,s)
 if not ms:return-10000+pl,None
 ao=al;v=-99999;bm=ms[0]
 for m in od(b,s,ms,tm,pl):
  x,_=sr(ap(b,m),4-s,d-1,-be,-al,pl+1)
  x=-x
  if x>v:v=x;bm=m
  al=max(al,v)
  if al>=be:
   if m not in K[pl]:K[pl][1]=K[pl][0];K[pl][0]=m
   break
 TT[k]=(v,bm,0 if v<=ao else 1 if v>=be else 2)
 return v,bm
def best(b,s):
 ms=mv(b,s)
 if len(ms)==1:return ms[0]
 global N,TT
 TT={};N=0;bm=ms[0]
 for d in range(1,D+1):
  try:
   v,m=sr(b,s,d,-99999,99999,0)
   if m:bm=m
  except A:break
 return bm
def sq(i):
 f,r=fr(i);return chr(97+f)+str(r+1)
def ps(u,p,o):
 q=urllib.request.Request(u+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 return json.loads(urllib.request.urlopen(q).read())
def pa(z):
 a=z.split();b=[0]*32
 for i,ch in enumerate(a[0]):b[i]={'b':1,'B':2,'w':3,'W':4}.get(ch,0)
 return b,1 if a[1]=='b' else 3
if __name__=='__main__':
 u=os.environ['MAKEFUN_ENV_URL']
 while True:
  g=ps(u,'/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   b,s=pa(g['position']);m=best(b,s);ms=''.join(sq(i) for i in m)
   try:g=ps(u,'/move',{'game':g['game'],'move':ms})
   except Exception:
    ok=False
    for x in g.get('legal_moves',[]):
     try:g=ps(u,'/move',{'game':g['game'],'move':x});ok=True;break
     except Exception:pass
    if not ok:break
