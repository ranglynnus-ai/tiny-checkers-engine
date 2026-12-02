import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh";NB=[]
for s in range(32):
 r=s//4;c=(s%4)*2+r%2;w=[]
 for dr,dc in ((1,-1),(1,1),(-1,-1),(-1,1)):
  m=j=-1
  if 0<=r+dr<8 and 0<=c+dc<8:m=(r+dr)*4+(c+dc)//2
  if 0<=r+2*dr<8 and 0<=c+2*dc<8:j=(r+2*dr)*4+(c+2*dc)//2
  w.append((m,j))
 NB.append(tuple(w))
def call(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as x:sys.exit(f"{p}: {x}")
def parse(t):
 b=[0,0,0,0];w=t.split()
 for i,ch in enumerate(w[0]):
  if ch in "bBwW":b["bBwW".index(ch)]|=1<<i
 b.append(w[1]=="w");return b
def C(bm,bk,wm,wk,s):
 om,ok=(bm,bk) if s==0 else (wm,wk);em,ek=(wm,wk) if s==0 else (bm,bk);o=[]
 def go(a,b,c,d,q,k,p,sc):
  h=False
  for j in ((0,1,2,3) if k else ((0,1) if s==0 else (2,3))):
   m,l=NB[q][j]
   if m<0 or l<0 or not (c|d)>>m&1 or (a|b|c|d)>>l&1:continue
   A,B,D,E=a,b,c,d;v=10
   if c>>m&1:D&=~(1<<m)
   else:E&=~(1<<m);v=30
   if k:B&=~(1<<q);B|=1<<l
   else:
    A&=~(1<<q)
    if (s==0 and l>=28) or (s==1 and l<4):B|=1<<l;o.append((p+(l,),(A,B,D,E) if s==0 else (D,E,A,B),sc+v));h=True;continue
    A|=1<<l
   h=True;go(A,B,D,E,l,k,p+(l,),sc+v)
  if not h and sc:o.append((p,(a,b,c,d) if s==0 else (c,d,a,b),sc))
 z=om|ok
 while z:
  x=z&-z;q=x.bit_length()-1;z-=x;go(om,ok,em,ek,q,bool(ok>>q&1),(q,),0)
 return o
def M(b):
 bm,bk,wm,wk,s=b;c=C(bm,bk,wm,wk,s)
 if c:return c
 om,ok=(bm,bk) if s==0 else (wm,wk);o=bm|bk|wm|wk;out=[];z=om|ok
 while z:
  x=z&-z;q=x.bit_length()-1;z-=x;k=bool(ok>>q&1)
  for j in ((0,1,2,3) if k else ((0,1) if s==0 else (2,3))):
   m=NB[q][j][0]
   if m<0 or o>>m&1:continue
   nb=[bm,bk,wm,wk];i=2*s
   nb[i]&=~(1<<q);pr=(s==0 and m>=28) or (s==1 and m<4)
   if k:nb[i+1]=nb[i+1]&~(1<<q)|1<<m
   elif pr:nb[i+1]|=1<<m
   else:nb[i]|=1<<m
   out.append(((q,m),tuple(nb),5 if pr else (m//4 if s==0 else 7-m//4)))
 return out
def E(bm,bk,wm,wk,s):
 v=0;np=0;ok=not(bm|wm)
 for bits,val,w,k in ((bm,100,0,0),(bk,170,0,1),(wm,100,1,0),(wk,170,1,1)):
  while bits:
   x=bits&-bits;q=x.bit_length()-1;bits-=x;np+=1;r=q//4;f=(q%4)*2+r%2
   z=(14-2*abs(r-3)-2*abs(f-3))*(3 if ok else 1) if k else (7-r if w else r)*7+(4 if r==(7 if w else 0) else 0)
   v+=(val+z) if not w else (-val-z)
 v+=(24-np)*2 if v>0 else -(24-np)*2 if v<0 else 0
 return v if s==0 else -v
T={};N=[0];B=32000;SEEN=set()
class X(Exception):pass
def Q(bm,bk,wm,wk,s,a,be,d):
 N[0]+=1
 if N[0]>B:raise X
 v=E(bm,bk,wm,wk,s)
 if v>=be:return be
 if v>a:a=v
 if d<=0:return a
 c=C(bm,bk,wm,wk,s);c.sort(key=lambda x:-x[2])
 for p,nb,sc in c:
  x=-Q(*nb,1-s,-be,-a,d-1)
  if x>=be:return be
  if x>a:a=x
 return a
def S(bm,bk,wm,wk,s,d,a,be,pl):
 N[0]+=1
 if N[0]>B:raise X
 if d<=0:return Q(bm,bk,wm,wk,s,a,be,4)
 if (bm,bk,wm,wk,s) in SEEN:return 0
 k=(bm,bk,wm,wk,s,d);t=T.get(k)
 if t and (not t[1] or t[1]==1 and t[0]>=be or t[1]==2 and t[0]<=a):return t[0]
 a0=a
 m=M((bm,bk,wm,wk,s))
 if not m:return -100000+pl
 m.sort(key=lambda x:-x[2])
 if t and t[2]:m.sort(key=lambda x:x[1]!=t[2])
 best=-10**9;bmv=None;f=1
 for p,nb,n in m:
  if f:v=-S(*nb,1-s,d-1,-be,-a,pl+1);f=0
  else:
   v=-S(*nb,1-s,d-1,-a-1,-a,pl+1)
   if a<v<be:v=-S(*nb,1-s,d-1,-be,-a,pl+1)
  if v>best:best=v;bmv=nb
  if best>a:a=best
  if a>=be:break
 T[k]=(best,1 if best>=be else 2 if best<=a0 else 0,bmv);return best
def H(b):
 if len(T)>120000:T.clear()
 N[0]=0;m=M(b)
 if len(m)<=1:return m[0] if m else None
 best=m[0]
 for d in range(1,24):
  try:
   cb=None;cs=-10**9;al=-10**9
   for p,nb,n in sorted(m,key=lambda x:x is not best):
    v=-S(*nb,1-b[4],d-1,-10**9,-al,1)
    if v>cs:cs=v;cb=(p,nb,n)
    if v>al:al=v
   best=cb
  except X:break
 return best
def nm(s):return F[(s%4)*2+s//4%2]+str(s//4+1)
while True:
 SEEN.clear();g=call("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=parse(g["position"]);SEEN.add(tuple(b));mv=H(tuple(b))
  g=call("/move",{"game":g["game"],"move":''.join(nm(s) for s in mv[0])})
