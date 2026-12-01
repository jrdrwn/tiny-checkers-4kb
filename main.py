import json,os,sys
from urllib.request import Request,urlopen
U=os.environ['MAKEFUN_ENV_URL']
def P(p,d):
 q=Request(U+p,data=json.dumps(d).encode(),headers={'content-type':'application/json'})
 with urlopen(q) as r:return json.load(r)
TF=[[]for _ in range(32)];TB=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for a in(-1,1):
  for b in(-1,1):
   x=r+a;y=f+b
   if 0<=x<8 and 0<=y<8:
    j=x*4+(y-x%2)//2;u=r+2*a;v=f+2*b
    (TF if a>0 else TB)[i].append((j,u*4+(v-u%2)//2 if 0<=u<8 and 0<=v<8 else -1))
   else:(TF if a>0 else TB)[i].append((-1,-1))
TA=[TF[i]+TB[i]for i in range(32)]
def J(b,s,i,p,o):
 q=b[i]
 for t,l in TA[i] if q&1==0 else TF[i] if s>0 else TB[i]:
  if l>=0 and b[t] and(b[t]<3)!=(s>0) and not b[l]:
   w=b[t];b[t]=0;b[i]=0;b[l]=q
   if q&1 and l//4==(7 if s>0 else 0):o.append(p+(l,))
   else:
    n=len(o);J(b,s,l,p+(l,),o)
    if len(o)==n:o.append(p+(l,))
   b[t]=w;b[i]=q;b[l]=0
 return o
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):J(b,s,i,(i,),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   for t,l in TA[i] if p&1==0 else TF[i] if s>0 else TB[i]:
    if t>=0 and not b[t]:m.append((i,t))
 return m
MP=[];KP=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;MP.append(r*7+(6 if 2<=f<=5 else 0));KP.append(10 if 2<=f<=5 else 0)
def E(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p==1:t+=100+MP[i];n+=1
  elif p==2:t+=170+KP[i];n+=1
  elif p==3:t-=100+MP[31-i];n+=1
  elif p==4:t-=170+KP[31-i];n+=1
 return t+t*(24-n)//48
def V(b,m):
 v=0
 for a,c in zip(m,m[1:]):
  if abs(c//4-a//4)==2:
   q=b[(a+c)//2+((a//4)&1)];v+=100 if q in(1,3)else 170
 p=b[m[0]]
 if p&1 and m[-1]//4==(7 if p==1 else 0):v+=60
 return v
def O(b,m):
 p=b[m[0]];b[m[0]]=0;c=[]
 for a,d in zip(m,m[1:]):
  if abs(d//4-a//4)==2:
   j=(a+d)//2+((a//4)&1);c.append((j,b[j]));b[j]=0
 b[m[-1]]=2 if p==1 and m[-1]//4==7 else 4 if p==3 and m[-1]//4==0 else p
 return p,c
def R(b,m,z):
 p,c=z;b[m[-1]]=0
 for j,q in c:b[j]=q
 b[m[0]]=p
TT={};NN=[0];KL=[0]*64;NC=25000
class A(Exception):pass
def S(b,s,d,a,e,y):
 NN[0]+=1
 if NN[0]>NC:raise A
 k=(bytes(b),s);v=TT.get(k)
 if v and v[0]>=d:
  if v[2]==0:return v[1]
  if v[2]==1 and v[1]>=e:return v[1]
  if v[2]==2 and v[1]<=a:return v[1]
 m=G(b,s)
 if not m:return y-100000
 if d<=0:
  c=[w for w in m if abs(w[1]//4-w[0]//4)==2]
  if not c:return s*E(b)
  m=c
 if len(m)>2:m.sort(key=lambda w:-V(b,w))
 elif len(m)==2 and V(b,m[0])<V(b,m[1]):m.reverse()
 h=v[3] if v else None
 if h in m:m.remove(h);m.insert(0,h)
 z=KL[y]
 if z in m and z!=m[0]:m.remove(z);m.insert(1,z)
 B=-10**9;o=a
 for w in m:
  u=O(b,w);x=-S(b,-s,d-1,-e,-a,y+1);R(b,w,u)
  if x>B:B=x;F=w
  if B>a:a=B
  if a>=e:
   if abs(w[1]//4-w[0]//4)==1:KL[y]=w
   break
 TT[k]=(d,B,1 if a>=e else 2 if B<=o else 0,F)
 return B
def H(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 NN[0]=0;B=m[0]
 for d in range(1,13):
  try:
   a=-10**9;C=B
   for w in m:
    u=O(b,w);x=-S(b,-s,d-1,-10**9,-a,1);R(b,w,u)
    if x>a:a=x;C=w
   B=C
  except A:break
 return B
FL="abcdefgh"
def Q(i):
 r=i//4;return FL[(i%4)*2+r%2]+str(r+1)
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  p=g['position'].split();M={'b':1,'B':2,'w':3,'W':4}
  b=[M.get(c,0)for c in p[0]];s=1 if p[1]=='b' else-1
  m=''.join(Q(i)for i in H(b,s))
  if m not in g['legal_moves']:m=g['legal_moves'][0]
  g=P('/move',{'game':g['game'],'move':m})
