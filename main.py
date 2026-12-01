import os,json,sys,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')
LIM=40000
R=[i//4 for i in range(32)]
F=[2*(i%4)+(i//4&1) for i in range(32)]
ST=[];JM=[]
for i in range(32):
 s=[];j=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  r=R[i]+a;f=F[i]+b
  if 0<=r<8 and 0<=f<8:s.append(r*4+f//2)
  r2=R[i]+2*a;f2=F[i]+2*b
  if 0<=r2<8 and 0<=f2<8:j.append((r2*4+f2//2,r*4+f//2))
 ST.append(s);JM.append(j)
PT=[9 if i<4 else 6*(i//4)+(i%4 in(1,2))*4 for i in range(32)]
KT=[12-2*(abs(R[i]-3.5)+abs(F[i]-3.5)) for i in range(32)]
Z=[[((i*4+k+1)*0x9E3779B97F4A7C15) for k in range(4)] for i in range(32)]
ZS=1<<63
B=[0]*32;E=0;H=0;N=0;TT={};HI={}
class X(Exception):pass
def val(p,i):
 if p==1:return 100+PT[i]
 if p==-1:return-100-PT[31-i]
 if p==2:return 300+KT[i]
 return-300-KT[i]
def pi(p):return(p<0)+(p*p==4)*2
def gen(sd,co=0):
 c=[]
 for s in range(32):
  p=B[s]
  if p*sd>0:c+=jmp(s,p,(s,))
 if c or co:return c
 m=[]
 for s in range(32):
  p=B[s]
  if p*sd>0:
   for d in ST[s]:
    if not B[d] and(p*p==4 or(R[d]-R[s])*sd>0):m.append((s,d))
 return m
def jmp(s,p,pa):
 o=[]
 for l,md in JM[s]:
  q=B[md]
  if q*p<0 and not B[l] and(p*p==4 or(R[l]-R[s])*p>0):
   B[md]=0;B[s]=0;B[l]=p
   np=pa+(l,)
   if(p==1 and R[l]==7)or(p==-1 and R[l]==0):o.append(np)
   else:
    t=jmp(l,p,np);o+=t if t else[np]
   B[md]=q;B[s]=p;B[l]=0
 return o
def do(m):
 global E,H
 po=B[m[0]];s=m[0];e=m[-1];cp=[]
 E-=val(po,s);H^=Z[s][pi(po)];B[s]=0
 for a,b in zip(m,m[1:]):
  if abs(R[b]-R[a])==2:
   r=(R[a]+R[b])//2;f=(F[a]+F[b])//2;t=r*4+f//2;q=B[t]
   cp.append((t,q));E-=val(q,t);H^=Z[t][pi(q)];B[t]=0
 pf=po*2 if(po==1 and R[e]==7)or(po==-1 and R[e]==0)else po
 E+=val(pf,e);H^=Z[e][pi(pf)];B[e]=pf
 H^=ZS
 return po,pf,cp
def undo(m,v):
 global E,H
 po,pf,cp=v;s=m[0];e=m[-1]
 E-=val(pf,e);H^=Z[e][pi(pf)];B[e]=0
 for t,q in cp:E+=val(q,t);H^=Z[t][pi(q)];B[t]=q
 E+=val(po,s);H^=Z[s][pi(po)];B[s]=po
 H^=ZS
def oky(m):
 if abs(R[m[1]]-R[m[0]])==2:
  v=0
  for a,b in zip(m,m[1:]):
   if abs(R[b]-R[a])==2:
    r=(R[a]+R[b])//2;f=(F[a]+F[b])//2;t=r*4+f//2;v+=100 if abs(B[t])==1 else 300
  return 10000+v
 p=B[m[0]];d=m[-1];s=m[0]
 if p*p==4:return HI.get(m,0)+KT[d]-KT[s]
 return HI.get(m,0)+(PT[d]-PT[s] if p>0 else PT[31-d]-PT[31-s])
def qs(a,b,sd):
 global N
 N+=1
 if N>LIM:raise X
 s=sd*E+4
 if s>=b:return b
 if s>a:a=s
 for m in gen(sd,1):
  v=do(m);w=-qs(-b,-a,-sd);undo(m,v)
  if w>=b:return b
  if w>a:a=w
 return a
def srch(d,a,b,sd):
 global N
 N+=1
 if N>LIM:raise X
 if d<=0:return qs(a,b,sd)
 e=TT.get(H)
 if e and e[0]>=d and(e[1]==0 or(e[1]==1 and e[2]>=b)or(e[1]==2 and e[2]<=a)):return e[2]
 mv=gen(sd)
 tm=e[3] if e else None
 mv.sort(key=lambda m:(m!=tm,-oky(m)))
 bv=-99999;bm=None;fl=2
 for i,m in enumerate(mv):
  q=len(m)==2 and abs(R[m[1]]-R[m[0]])==1
  v=do(m)
  if i==0:w=-srch(d-1,-b,-a,-sd)
  else:
   dd=d-1-(q and i>2 and d>=3)
   w=-srch(dd,-a-1,-a,-sd)
   if w>a and dd<d-1:w=-srch(d-1,-a-1,-a,-sd)
   if w>a and w<b:w=-srch(d-1,-b,-a,-sd)
  undo(m,v)
  if w>bv:bv=w;bm=m
  if w>=b:
   if q:HI[m]=HI.get(m,0)+d*d
   TT[H]=(d,1,bv,bm);return bv
  if w>a:a=w;fl=0
 TT[H]=(d,fl,bv,bm);return bv
def choose(sd):
 global N
 if len(TT)>400000:TT.clear()
 N=0;mv=gen(sd);best=mv[0];d=0
 while N<LIM:
  d+=1
  try:srch(d,-99999,99999,sd)
  except X:break
  e=TT.get(H)
  if e and e[3]:best=e[3]
 return best
def parse(p):
 global B,E,H
 B=[0]*32;E=0;H=0
 s,sd,_=p.split()
 sd=1 if sd=='b' else -1
 for i,c in enumerate(s):
  q={'b':1,'w':-1,'B':2,'W':-2}.get(c)
  if q:B[i]=q;E+=val(q,i);H^=Z[i][pi(q)]
 if sd<0:H^=ZS
 return sd
def NM(i):return chr(97+F[i])+str(R[i]+1)
def post(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(q,timeout=30))
while 1:
 g=post('/game',{})
 if g.get('status')=='done':break
 sd=parse(g['position'])
 mv=gen(sd)
 if not mv:post('/resign',{'game':g['game']});continue
 ch=choose(sd)
 cs=''.join(NM(x) for x in ch)
 lm=g.get('legal_moves') or []
 if lm and cs not in lm:
  print('FB',cs,file=sys.stderr);cs=lm[0]
 post('/move',{'game':g['game'],'move':cs})
