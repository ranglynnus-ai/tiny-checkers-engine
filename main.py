import json,os,zlib,base64,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")
F="abcdefgh";D=((1,-1),(1,1),(-1,-1),(-1,1));MV=[([],[],[])for _ in" "*32];JP=[([],[],[])for _ in" "*32]
def RF(s):return s//4,(s%4)*2+(s>>2&1)
def CR(s,x):return(x>=28,x<4)[s]
for s in range(32):
 r,f=RF(s)
 for t,ds in(0,D[:2]),(1,D[2:]),(2,D):
  for dr,dc in ds:
   r1,f1=r+dr,f+dc
   if 0<=r1<8 and 0<=f1<8:
    m=r1*4+(f1-(r1&1))//2;MV[s][t].append(m)
    r2,f2=r+2*dr,f+2*dc
    if 0<=r2<8 and 0<=f2<8:JP[s][t].append((m,r2*4+(f2-(r2&1))//2))
def call(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q) as x:return json.load(x)
def bits(z):
 while z:
  y=z&-z;yield y.bit_length()-1;z-=y
def caps(bm,bk,wm,wk,s):
 om,ok=((bm,bk),(wm,wk))[s];e=((wm,wk),(bm,bk))[s];out=[]
 def go(a,b,c,d,q,k,p,n):
  z0=len(out);o=a|b|c|d
  for m,l in JP[q][k*2 or s]:
   if not(c|d)>>m&1 or o>>l&1:continue
   A,B,C,D=a,b,c,d
   if c>>m&1:C&=~(1<<m)
   else:D&=~(1<<m)
   if k:B=B&~(1<<q)|1<<l
   else:
    A&=~(1<<q)
    if CR(s,l):
     B|=1<<l;out.append((p+(l,),(A,B,C,D)if s==0 else(C,D,A,B),n+1));continue
    A|=1<<l
   go(A,B,C,D,l,k,p+(l,),n+1)
  if len(out)==z0 and n:out.append((p,(a,b,c,d)if s==0 else(c,d,a,b),n))
 for q in bits(om|ok):go(om,ok,e[0],e[1],q,ok>>q&1,(q,),0)
 return out
def moves(bm,bk,wm,wk,s):
 c=caps(bm,bk,wm,wk,s)
 if c:return c
 B=[bm,bk,wm,wk];oi=s*2;occ=bm|bk|wm|wk;out=[]
 for q in bits(B[oi]|B[oi+1]):
  k=B[oi+1]>>q&1
  for m in MV[q][k*2 or s]:
   if occ>>m&1:continue
   A=B[:]
   if k:A[oi+1]=A[oi+1]&~(1<<q)|1<<m
   else:
    A[oi]&=~(1<<q)
    if CR(s,m):A[oi+1]|=1<<m
    else:A[oi]|=1<<m
   out.append(((q,m),tuple(A),0))
 return out
NW=[x-256 if x>127 else x for x in zlib.decompress(base64.b64decode("eNotyjEOwiAYQGETr2DSLkIJVrRYxMR4/wswaAFbSwV+aqqDd1AT3/BND5d0hQgpMMII/SGULgnj1ezbPF9kdMuyXB45P8l1KcVmf6jZToiqFoL9nr7tIPjgR0gQUxohQAzBp+HuorPN1WpjbhdtbaNjf1atUQqerpse79f0AU8kPDY="))]
NB=-2
def MR(q):
 return 31-q
def ev(bm,bk,wm,wk,s):
 om,ok,em,ek=((bm,bk,wm,wk),(wm,wk,bm,bk))[s];v=NB
 for bs,o in((om,0),(ok,32),(em,64),(ek,96)):
  for q in bits(bs):v+=NW[o+(MR(q)if s else q)]
 return v*200//32
T={};N=[0];SN=set();KL={};HI={};C=int.bit_count;I=10**9
class X(Exception):pass
def tick():
 N[0]+=1
 if N[0]>32000:raise X
def Q(B,s,a,be,d):
 tick()
 a=max(a,sp:=ev(*B,s))
 if a>=be:return be
 if d<=0:return a
 c=caps(*B,s)
 if not c:return a
 c.sort(key=lambda x:-x[2])
 for p,nb,vw in c:
  if sp+vw*170<a:continue
  x=-Q(nb,1-s,-be,-a,d-1)
  if x>=be:return be
  if x>a:a=x
 return a
def S(B,s,d,a,be,pl):
 tick()
 if pl and B in SN:return 0
 if d<=0:return Q(B,s,a,be,6)
 k=B+(s,);e=T.get(k);oa=a;bmv=None
 if e and e[0]>=d:
  ef,es,bmv=e[1:]
  if ef==0:return es
  if ef==1:a=max(a,es)
  else:be=min(be,es)
  if a>=be:return es
 m=moves(*B,s)
 if not m:return-100000+pl
 kl=KL.get(pl)
 m.sort(key=lambda x:(x[0]==bmv,x[2],x[0]==kl,HI.get(x[0],0)),reverse=True)
 best=-I
 for i,(p,nb,vv)in enumerate(m):
  z=d-1-(d>=3 and not vv and i>=3)
  x=-S(nb,1-s,z,-be,-a,pl+1)if i==0 else-S(nb,1-s,z,-a-1,-a,pl+1)
  if z<d-1 and x>a:x=-S(nb,1-s,d-1,-a-1,-a,pl+1)
  if i and a<x<be:x=-S(nb,1-s,d-1,-be,-a,pl+1)
  if x>best:best=x;bp=p
  if best>a:a=best
  if a>=be:
   if not vv:KL[pl]=p;HI[p]=HI.get(p,0)+d*d
   break
 if len(T)>120000:T.clear()
 T[k]=(d,(best>=be)+(best<=oa)*2,best,bp)
 return best
def H(bm,bk,wm,wk,s):
 N[0]=0;cand=[("".join(F[f]+str(r+1)for r,f in map(RF,p)),nb)for p,nb,vv in moves(bm,bk,wm,wk,s)]
 if len(cand)<2:return cand[0][0]
 best=cand[0][0]
 for d in range(1,30):
  try:
   cb=None;al=-I
   for mv,nb in sorted(cand,key=lambda x:x[0]!=best):
    v=-S(nb,1-s,d-1,-I,-al,1)
    if v>al:al=v;cb=mv
   best=cb
  except X:break
 return best
while True:
 g=call("/game",{})
 if g["status"]=="done":break
 SN.clear()
 while g["status"]=="your_move":
  t=g["position"].split();b=[sum(1<<i for i in range(32)if t[0][i]==c)for c in"bBwW"]
  SN.add(tuple(b));mv=H(*b,t[1]=="w")
  g=call("/move",{"game":g["game"],"move":mv})
