import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
def post(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 with u.urlopen(q)as r:return json.load(r)
F="abcdefgh"
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 for d,(a,c)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+c;S[i][d]=x*4+y//2 if 0<=x<8 and 0<=y<8 else-1
  x,y=r+2*a,f+2*c;J[i][d]=x*4+y//2 if 0<=x<8 and 0<=y<8 else-1
DD=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
Z=[[(i*97+j*13+1)*2654435761&((1<<64)-1)for j in range(32)]for i in range(5)]
PT=[];KT=[];V=[[0]*32 for _ in range(5)]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2
 PT+=[7*r+(6-abs(2*f-7))//2+(9 if r==0 else 0)];KT+=[12-abs(2*f-7)-abs(2*r-7)]
for i in range(32):V[3][i]=100+PT[i];V[4][i]=300+KT[i];V[1][i]=-100-PT[31-i];V[0][i]=-300-KT[31-i]
H=0;N=0;E=0;LIM=40000;TT={};Y={}
class AB(Exception):pass
def K(m):return-m[2]-Y.get(m[0],0)
def jumps(b,i,p,s,path,caps,val):
 o=[]
 for d in DD[p+2]:
  m=S[i][d];t=J[i][d]
  if m>=0 and t>=0 and b[m]*s<0 and b[t]==0:
   q=b[m];b[m]=0;b[i]=0;b[t]=p
   w=val+(3 if abs(q)==2 else 1)
   if abs(p)==1 and(t>=28 if s>0 else t<4):o.append((path+(t,),caps+(m,),w))
   else:o+=jumps(b,t,p,s,path+(t,),caps+(m,),w)or[(path+(t,),caps+(m,),w)]
   b[m]=q;b[i]=p;b[t]=0
 return o
def gen(b,s):
 c=[];m=[]
 for i,p in enumerate(b):
  if p*s>0:
   c+=jumps(b,i,p,s,(i,),(),100)
   for d in DD[p+2]:
    t=S[i][d]
    if t>=0 and b[t]==0:m.append(((i,t),(),V[p+2][t]-V[p+2][i]))
 return c or m
def do(b,m):
 global H,E
 p=b[m[0][0]];b[m[0][0]]=0;H^=Z[p+2][m[0][0]];E-=V[p+2][m[0][0]]
 k=[]
 for c in m[1]:
  q=b[c];k.append((c,q));b[c]=0;H^=Z[q+2][c];E-=V[q+2][c]
 t=m[0][-1]
 n=2*(1 if p>0 else-1)if abs(p)==1 and(t>=28 if p>0 else t<4)else p
 b[t]=n;H^=Z[n+2][t];E+=V[n+2][t]
 return p,k
def undo(b,m,p,k):
 global H,E
 t=m[0][-1];n=b[t];b[t]=0;H^=Z[n+2][t];E-=V[n+2][t]
 b[m[0][0]]=p;H^=Z[p+2][m[0][0]];E+=V[p+2][m[0][0]]
 for c,q in k:b[c]=q;H^=Z[q+2][c];E+=V[q+2][c]
def qs(b,s,a,be,pl):
 global N
 N+=1
 if N>LIM:raise AB
 v=E*s+4
 if v>=be:return be
 if v>a:a=v
 if pl>40:return a
 ms=[];q=0
 for i,p in enumerate(b):
  if p*s>0:
   ms+=jumps(b,i,p,s,(i,),(),100)
   for d in DD[p+2]:
    t=S[i][d]
    if t>=0 and b[t]==0:q=1
 if not ms:return a if q else-100000+pl
 ms.sort(key=K)
 for m in ms:
  p,k=do(b,m)
  v=-qs(b,-s,-be,-a,pl+1)
  undo(b,m,p,k)
  if v>=be:return be
  if v>a:a=v
 return a
def srch(b,s,d,a,be,pl):
 global N
 N+=1
 if N>LIM:raise AB
 e=TT.get((H,s));bm=None;a0=a
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>a:a=e[2]
  elif e[1]==2 and e[2]<be:be=e[2]
  if a>=be:return e[2]
  bm=e[3]
 if d<=0:return qs(b,s,a,be,pl)
 ms=gen(b,s)
 if not ms:return-100000+pl
 ms.sort(key=K)
 if bm:
  try:ms.remove(bm);ms.insert(0,bm)
  except ValueError:pass
 bv=-1000000;bb=None
 for j,m in enumerate(ms):
  p,k=do(b,m)
  r=d-1-(j>2 and not m[1] and d>2)
  v=-srch(b,-s,r,-be,-a,pl+1)if j==0 else-srch(b,-s,r,-a-1,-a,pl+1)
  if j and a<v<be:v=-srch(b,-s,d-1,-be,-a,pl+1)
  undo(b,m,p,k)
  if v>bv:bv=v;bb=m
  if v>a:a=v
  if a>=be:
   if not m[1]:Y[m[0]]=Y.get(m[0],0)+d
   TT[(H,s)]=(d,1,bv,bb);return bv
 TT[(H,s)]=(d,0 if bv>a0 else 2,bv,bb)
 return bv
def choose(b,s):
 global N
 ms=gen(b,s)
 if len(ms)==1:return ms[0],0,1
 N=0;best=ms[0];bd=0;ms.sort(key=K)
 for d in range(1,16):
  try:
   bv=-1000000;bm=best
   for m in ms:
    p,k=do(b,m)
    v=-srch(b,-s,d-1,-1000000,-bv,1)
    undo(b,m,p,k)
    if v>bv:bv=v;bm=m
   best=bm;bd=d
  except AB:break
 return best,N,bd
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  f=g["position"].split();b=[[0,1,2,-1,-2]["bBwW".find(c)+1]for c in f[0]];s=1 if f[1]=="b" else-1
  H=0;E=0
  for i,p in enumerate(b):
   if p:H^=Z[p+2][i];E+=V[p+2][i]
  m,n,d=choose(b,s)
  mv="".join(F[(x%4)*2+(x//4)%2]+str(x//4+1)for x in m[0])
  if mv not in g["legal_moves"]:
   print("FB");mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
