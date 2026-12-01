import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
N=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;N.append(tuple(((r+dr)*4+((f+df)//2) if 0<=r+dr<8 and 0<=f+df<8 else -1,(r+2*dr)*4+((f+2*df)//2) if 0<=r+2*dr<8 and 0<=f+2*df<8 else -1) for dr,df in ((1,-1),(1,1),(-1,-1),(-1,1))))
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as x:sys.exit(f"{p}: {x}")
def B(t):
 b=[0,0,0,0]
 for i,c in enumerate(t.split()[0]):
  if c in "bBwW":b["bBwW".index(c)]|=1<<i
 return b
def C(bm,bk,wm,wk,s):
 om,ok=(bm,bk) if s==0 else (wm,wk);em,ek=(wm,wk) if s==0 else (bm,bk);R=[]
 def D(cm,ck,em,ek,q,k,p,n):
  f=False;d=((1,-1),(1,1),(-1,-1),(-1,1)) if k else ((1,-1),(1,1)) if s==0 else ((-1,-1),(-1,1))
  for j,(dr,df) in enumerate(d):
   m,l=N[q][(0 if dr==1 else 2)+(0 if df==1 else 1)]
   if m<0 or l<0 or not (em|ek)>>m&1 or (cm|ck|em|ek)>>l&1:continue
   a,b,c,dd=cm,ck,em,ek
   if em>>m&1:c&=~(1<<m)
   else:dd&=~(1<<m)
   if k:b&=~(1<<q);b|=1<<l
   else:
    a&=~(1<<q)
    if (s==0 and l>=28) or (s==1 and l<4):
     b|=1<<l;R.append((p+(l,),(a,b,c,dd) if s==0 else (c,dd,a,b),n+1));f=True;continue
    a|=1<<l
   f=True;D(a,b,c,dd,l,k,p+(l,),n+1)
  if not f and n:R.append((p,(cm,ck,em,ek) if s==0 else (em,ek,cm,ck),n))
 o=om|ok
 while o:
  x=o&-o;q=x.bit_length()-1;o-=x;D(om,ok,em,ek,q,bool(ok>>q&1),(q,),0)
 return R
def M(b):
 bm,bk,wm,wk,s=b;c=C(bm,bk,wm,wk,s)
 if c:return c
 om,ok=(bm,bk) if s==0 else (wm,wk);o=bm|bk|wm|wk;R=[]
 while om|ok:
  x=(om|ok)&-(om|ok);q=x.bit_length()-1;om-=x if (om>>q&1) else 0;ok-=x if (ok>>q&1) else 0
  k=bool((bk if s==0 else wk)>>q&1)
  for j,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1)) if k else ((1,-1),(1,1)) if s==0 else ((-1,-1),(-1,1))):
   m=N[q][(0 if dr==1 else 2)+(0 if df==1 else 1)][0]
   if m<0 or o>>m&1:continue
   if s==0:
    a,b=bm,bk
    if k:b=(b&~(1<<q))|1<<m
    else:
     a&=~(1<<q)
     if m>=28:b|=1<<m
     else:a|=1<<m
    R.append(((q,m),(a,b,wm,wk),0))
   else:
    a,b=wm,wk
    if k:b=(b&~(1<<q))|1<<m
    else:
     a&=~(1<<q)
     if m<4:b|=1<<m
     else:a|=1<<m
    R.append(((q,m),(bm,bk,a,b),0))
 return R
def V(bm,bk,wm,wk,s):
 v=0
 for bits,val,w,k in ((bm,100,0,0),(bk,160,0,1),(wm,100,1,0),(wk,160,1,1)):
  while bits:
   x=bits&-bits;q=x.bit_length()-1;bits-=x;r=q//4;f=(q%4)*2+r%2;z=(r*5 if not w else (7-r)*5) if not k else 10-2*abs(r-3)-2*abs(f-3);v+=(-val-z if w else val+z)
 return v if s==0 else -v
T={};NOD=[0];LIM=[16000]
class A(Exception):pass
def Q(bm,bk,wm,wk,s,a,be,d):
 NOD[0]+=1
 if NOD[0]>LIM[0]:raise A
 v=V(bm,bk,wm,wk,s)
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
 NOD[0]+=1
 if NOD[0]>LIM[0]:raise A
 if d<=0:return Q(bm,bk,wm,wk,s,a,be,4)
 k=(bm,bk,wm,wk,s,d)
 if k in T:return T[k]
 m=M((bm,bk,wm,wk,s))
 if not m:return -100000+pl
 m.sort(key=lambda x:-x[2])
 best=-10**9
 for p,nb,n in m:
  v=-S(nb[0],nb[1],nb[2],nb[3],1-s,d-1,-be,-a,pl+1)
  if v>best:best=v
  if best>a:a=best
  if a>=be:break
 T[k]=best;return best
def CH(b):
 global T;T={};NOD[0]=0
 m=M(b)
 if len(m)<=1:return m[0] if m else None
 best=m[0]
 for d in (2,4,6,8,10):
  try:
   cb=None;cs=-10**9;al=-10**9
   for p,nb,n in sorted(m,key=lambda x:0 if x is best else 1):
    v=-S(nb[0],nb[1],nb[2],nb[3],1-b[4],d-1,-10**9,-al,1)
    if v>cs:cs=v;cb=(p,nb,n)
    if v>al:al=v
   best=cb
  except A:break
 return best
def SN(s):return F[(s%4)*2+(s//4)%2]+str(s//4+1)
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=B(g["position"]);b.append(g["position"].split()[1]=="w")
  mv=CH(tuple(b))
  g=P("/move",{"game":g["game"],"move":''.join(SN(s) for s in mv[0])})
