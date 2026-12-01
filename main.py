import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh";NB=[]
for s in range(32):
 r=s//4;c=(s%4)*2+r%2;w=[]
 for dr,dc in ((1,-1),(1,1),(-1,-1),(-1,1)):
  m=-1;j=-1
  if 0<=r+dr<8 and 0<=c+dc<8:m=(r+dr)*4+((c+dc)//2)
  if 0<=r+2*dr<8 and 0<=c+2*dc<8:j=(r+2*dr)*4+((c+2*dc)//2)
  w.append((m,j))
 NB.append(tuple(w))
def call(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as x:sys.exit(f"{p}: {x}")
def parse(t):
 b=[0,0,0,0]
 for i,ch in enumerate(t.split()[0]):
  if ch in "bBwW":b["bBwW".index(ch)]|=1<<i
 return b
def C(bm,bk,wm,wk,s):
 om,ok=(bm,bk) if s==0 else (wm,wk);em,ek=(wm,wk) if s==0 else (bm,bk);o=[]
 def go(a,b,c,d,q,k,p,n):
  h=False;ds=((1,-1),(1,1),(-1,-1),(-1,1)) if k else ((1,-1),(1,1)) if s==0 else ((-1,-1),(-1,1))
  for j,(dr,dc) in enumerate(ds):
   m,l=NB[q][(0 if dr==1 else 2)+(0 if dc==1 else 1)]
   if m<0 or l<0 or not (c|d)>>m&1 or (a|b|c|d)>>l&1:continue
   A,B,D,E=a,b,c,d
   if c>>m&1:D&=~(1<<m)
   else:E&=~(1<<m)
   if k:B&=~(1<<q);B|=1<<l
   else:
    A&=~(1<<q)
    if (s==0 and l>=28) or (s==1 and l<4):B|=1<<l;o.append((p+(l,),(A,B,D,E) if s==0 else (D,E,A,B),n+1));h=True;continue
    A|=1<<l
   h=True;go(A,B,D,E,l,k,p+(l,),n+1)
  if not h and n:o.append((p,(a,b,c,d) if s==0 else (c,d,a,b),n))
 z=om|ok
 while z:
  x=z&-z;q=x.bit_length()-1;z-=x;go(om,ok,em,ek,q,bool(ok>>q&1),(q,),0)
 return o
def M(b):
 bm,bk,wm,wk,s=b;c=C(bm,bk,wm,wk,s)
 if c:return c
 om,ok=(bm,bk) if s==0 else (wm,wk);o=bm|bk|wm|wk;out=[]
 while om|ok:
  x=(om|ok)&-(om|ok);q=x.bit_length()-1;om-=x if om>>q&1 else 0;ok-=x if ok>>q&1 else 0
  k=bool((bk if s==0 else wk)>>q&1);ds=((1,-1),(1,1),(-1,-1),(-1,1)) if k else ((1,-1),(1,1)) if s==0 else ((-1,-1),(-1,1))
  for j,(dr,dc) in enumerate(ds):
   m=NB[q][(0 if dr==1 else 2)+(0 if dc==1 else 1)][0]
   if m<0 or o>>m&1:continue
   if s==0:
    a,b=bm,bk
    if k:b=(b&~(1<<q))|1<<m
    else:
     a&=~(1<<q)
     if m>=28:b|=1<<m
     else:a|=1<<m
    out.append(((q,m),(a,b,wm,wk),0))
   else:
    a,b=wm,wk
    if k:b=(b&~(1<<q))|1<<m
    else:
     a&=~(1<<q)
     if m<4:b|=1<<m
     else:a|=1<<m
    out.append(((q,m),(bm,bk,a,b),0))
 return out
def E(bm,bk,wm,wk,s):
 v=0
 for bits,val,w,k in ((bm,100,0,0),(bk,170,0,1),(wm,100,1,0),(wk,170,1,1)):
  while bits:
   x=bits&-bits;q=x.bit_length()-1;bits-=x;r=q//4;f=(q%4)*2+r%2;z=14-2*abs(r-3)-2*abs(f-3) if k else (r*6 if not w else (7-r)*6);v+=(-val-z if w else val+z)
 return v if s==0 else -v
T={};N=[0]
class X(Exception):pass
def Q(bm,bk,wm,wk,s,a,be,d):
 N[0]+=1
 if N[0]>16000:raise X
 v=E(bm,bk,wm,wk,s)
 if v>=be:return be
 if v>a:a=v
 if d<=0:return a
 c=C(bm,bk,wm,wk,s);c.sort(key=lambda x:-x[2])
 for p,nb,n in c:
  x=-Q(nb[0],nb[1],nb[2],nb[3],1-s,-be,-a,d-1)
  if x>=be:return be
  if x>a:a=x
 return a
def S(bm,bk,wm,wk,s,d,a,be,pl):
 N[0]+=1
 if N[0]>16000:raise X
 if d<=0:return Q(bm,bk,wm,wk,s,a,be,4)
 k=(bm,bk,wm,wk,s,d)
 if k in T:return T[k]
 m=M((bm,bk,wm,wk,s))
 if not m:return -100000+pl
 m.sort(key=lambda x:-x[2]);best=-10**9
 for p,nb,n in m:
  v=-S(nb[0],nb[1],nb[2],nb[3],1-s,d-1,-be,-a,pl+1)
  if v>best:best=v
  if best>a:a=best
  if a>=be:break
 T[k]=best;return best
def H(b,seen):
 T.clear();N[0]=0;m=M(b)
 if len(m)<=1:return m[0] if m else None
 best=m[0]
 for d in (2,4,6,8,10):
  try:
   cb=None;cs=-10**9;al=-10**9
   for p,nb,n in sorted(m,key=lambda x:0 if x is best else 1):
    v=-S(nb[0],nb[1],nb[2],nb[3],1-b[4],d-1,-10**9,-al,1)-20*seen.get(nb,0)
    if v>cs:cs=v;cb=(p,nb,n)
    if v>al:al=v
   best=cb
  except X:break
 return best
def nm(s):return F[(s%4)*2+(s//4)%2]+str(s//4+1)
seen={}
while True:
 g=call("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=parse(g["position"]);b.append(g["position"].split()[1]=="w");mv=H(tuple(b),seen);seen[tuple(mv[1])]=seen.get(tuple(mv[1]),0)+1
  g=call("/move",{"game":g["game"],"move":''.join(nm(s) for s in mv[0])})
