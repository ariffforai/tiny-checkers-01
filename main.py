import os,json,urllib.request as q
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:18080')
G=130
Z=[x*0x9E3779B97F4A7C15%(1<<64) for x in range(1,130)]
I=lambda r,f:r*4+(f-(r&1))//2
N=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);t=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   X,Y=r+2*a,f+2*b
   t.append((I(x,y),I(X,Y) if 0<=X<8 and 0<=Y<8 else -1,a))
 N.append(t)
M=[];K=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1)
 M.append(r*7+9*(r==0)+min(f,7-f))
 K.append(8-abs(r-3)-abs(f-3))
B=[0]*32;S=1;E=0;H=0;n=0;L=40000;O=0
T={};HT={};KL={};ST=[]
class A(Exception):pass
def V(p,i):return ((G,100)[p&1]+(K,M)[p&1][(31-i,i)[p<3]])*(1,-1)[p>2]
def J(s,q,v,path,caps,out):
 c=0
 for t,j,w in N[q]:
  if j>=0 and (v%2==0 or (w>0)==(s>0)):
   m=B[t]
   if m and (m<3)!=(s>0) and not B[j]:
    B[q]=0;B[t]=0;B[j]=v;path.append(j);caps.append(t)
    if v&1 and (j>27,j<4)[s<0]:out.append((tuple(path),tuple(caps)))
    else:J(s,j,v,path,caps,out)
    path.pop();caps.pop();B[q]=v;B[t]=m;B[j]=0;c=1
 if not c and len(path)>1:out.append((tuple(path),tuple(caps)))
def gen(s):
 out=[]
 for i,p in enumerate(B):
  if p and (p<3)==(s>0):J(s,i,p,[i],[],out)
 if out:return out,1
 for i,p in enumerate(B):
  if p and (p<3)==(s>0):
   for t,j,w in N[i]:
    if not B[t] and (p%2==0 or (w>0)==(s>0)):out.append(((i,t),()))
 return out,0
def do(m):
 global E,H,S
 a=m[0][0];b=m[0][-1];p=B[a];v=p+(p==1 and b>27 or p==3 and b<4)
 d=V(v,b)-V(p,a);h=Z[a*4+p-1]^Z[b*4+v-1]
 B[a]=0;B[b]=v
 cc=[]
 for c in m[1]:
  w=B[c];d-=V(w,c);h^=Z[c*4+w-1];B[c]=0;cc.append((c,w))
 E+=d;H^=h;S=-S;H^=Z[128];ST.append((m,d,h,p,cc))
def undo():
 global E,H,S
 m,d,h,p,cc=ST.pop()
 B[m[0][0]]=p;B[m[0][-1]]=0
 for c,w in cc:B[c]=w
 E-=d;H^=h;S=-S;H^=Z[128]
def qs(a,b):
 global n
 n+=1
 if n>L:raise A
 e=E*S+4
 if e>=b:return e
 if e>a:a=e
 ms,c=gen(S)
 if not c:return a
 ms.sort(key=lambda m:sum((G,100)[B[z]&1] for z in m[1]),reverse=True)
 for m in ms:
  do(m);x=-qs(-b,-a);undo()
  if x>=b:return x
  if x>a:a=x
 return a
def sr(d,a,b,y):
 global n
 n+=1
 if n>L:raise A
 if d<=0:return qs(a,b)
 ao=a;e=E*S+4
 t=T.get(H)
 if t and t[0]>=d and(t[2]==0 or t[2]==1 and t[1]>=b or t[2]==2 and t[1]<=a):return t[1]
 ms,c=gen(S)
 if not ms:return -99999+y
 if d<3 and not c and e+130*d<=a:return e
 bm=t[3] if t else None
 def o(m):
  x=HT.get(m,0)
  if m==bm:x+=99999
  if c:
   for z in m[1]:x+=(G,100)[B[z]&1]
  else:
   if KL.get(y)==m:x+=5000
   p=B[m[0][0]];x+=S*(V(p,m[0][-1])-V(p,m[0][0]))
  return x
 ms.sort(key=o,reverse=True)
 for i,m in enumerate(ms):
  do(m)
  if i:
   r=d-1-(d>2 and not c and i>2)
   x=-sr(r,-a-1,-a,y+1)
   if x>a:x=-sr(d-1,-b,-a,y+1)
  else:x=-sr(d-1,-b,-a,y+1)
  undo()
  if x>=b:
   if not c:HT[m]=HT.get(m,0)+d*d;KL[y]=m
   T[H]=(d,x,1,m)
   return x
  if x>a:a=x;bm=m
 T[H]=(d,a,0 if a>ao else 2,bm)
 if len(T)>400000:T.clear()
 return a
def ch():
 global n,L,O
 ms,c=gen(S)
 if not ms:return None
 if len(ms)==1:return ms[0]
 L=40000>>((O>21000000)+(O>28000000))
 best=ms[0]
 for d in range(1,40):
  n=0;bb=best;a=-10**9
  try:
   ms.sort(key=lambda m:(m==best,HT.get(m,0)),reverse=True)
   for m in ms:
    do(m);x=-sr(d-1,-10**9,-a,1);undo()
    if x>a:a=x;bb=m
  except A:
   O+=n;break
  O+=n;best=bb
 return best
def parse(p):
 global B,S,E,H
 ST.clear()
 w=p.split();B=[0]*32;E=0;H=0
 for i,ch in enumerate(w[0]):
  B[i]='.bBwW'.index(ch)
  if B[i]:E+=V(B[i],i);H^=Z[i*4+B[i]-1]
 S=(1,-1)[w[1]=='w']
 if S<0:H^=Z[128]
def post(u,d):
 try:
  r=q.urlopen(q.Request(U+u,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'}))
  return json.load(r)
 except Exception:return {}
A2=lambda i:chr(97+2*(i%4)+(i//4&1))+str(i//4+1)
if __name__=='__main__':
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move' and 'position' in g:
   parse(g['position'])
   m=ch()
   s=''.join(A2(i) for i in m[0]) if m else ''
   lm=g.get('legal_moves') or []
   if s not in lm:
    if not lm:break
    s=lm[0]
   g=post('/move',{'game':g['game'],'move':s})
 print('TOT',O)
