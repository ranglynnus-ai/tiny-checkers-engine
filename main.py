import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh";D=((1,-1),(1,1),(-1,-1),(-1,1));MV=[([],[],[]) for _ in range(32)];JP=[([],[],[]) for _ in range(32)]
def RF(s):return s//4,(s%4)*2+((s//4)&1)
def CR(s,x):return x>=28 if s==0 else x<4
for s in range(32):
 r,f=RF(s)
 for t,ds in enumerate((D[:2],D[2:],D)):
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
  x=z&-z;yield x.bit_length()-1;z-=x
def caps(bm,bk,wm,wk,s):
 om,ok=(bm,bk) if s==0 else (wm,wk);e=(wm,wk) if s==0 else (bm,bk);out=[]
 def go(a,b,c,d,q,k,p,n):
  z0=len(out);o=a|b|c|d
  for m,l in JP[q][2 if k else s]:
   if not (c|d)>>m&1 or o>>l&1:continue
   A,B,C,D=a,b,c,d
   if c>>m&1:C&=~(1<<m)
   else:D&=~(1<<m)
   if k:B=B&~(1<<q)|1<<l
   else:
    A&=~(1<<q)
    if CR(s,l):
     B|=1<<l;out.append((p+(l,),(A,B,C,D) if s==0 else (C,D,A,B),n+1));continue
    A|=1<<l
   go(A,B,C,D,l,k,p+(l,),n+1)
  if len(out)==z0 and n:out.append((p,(a,b,c,d) if s==0 else (c,d,a,b),n))
 for q in bits(om|ok):go(om,ok,e[0],e[1],q,ok>>q&1,(q,),0)
 return out
def moves(bm,bk,wm,wk,s):
 c=caps(bm,bk,wm,wk,s)
 if c:return c
 B=[bm,bk,wm,wk];oi=s*2;occ=bm|bk|wm|wk;out=[]
 for q in bits(B[oi]|B[oi+1]):
  k=B[oi+1]>>q&1
  for m in MV[q][2 if k else s]:
   if occ>>m&1:continue
   A=list(B)
   if k:A[oi+1]=A[oi+1]&~(1<<q)|1<<m
   else:
    A[oi]&=~(1<<q)
    if CR(s,m):A[oi+1]|=1<<m
    else:A[oi]|=1<<m
   out.append(((q,m),tuple(A),0))
 return out
def ev(bm,bk,wm,wk,s):
 mat=(bm.bit_count()-wm.bit_count())*100+(bk.bit_count()-wk.bit_count())*185
 tot=0;pos=0
 for bs,sg,k in ((bm,1,0),(wm,-1,0),(bk,1,1),(wk,-1,1)):
  tot+=bs.bit_count()
  for q in bits(bs):
   r,f=RF(q)
   if k:pos+=sg*(12-2*abs(r-3)-2*abs(f-3))
   else:
    a=r if sg>0 else 7-r;pos+=sg*(6*a+14*(a==0))
 v=mat+pos
 if mat:v+=(24-tot)*3*((mat>0)*2-1)
 if tot<=10 and abs(mat)>=150:
  sg=(mat>0)*2-1;win=bk if sg>0 else wk
  for q in bits((wm|wk) if sg>0 else (bm|bk)):
   r,f=RF(q);v+=sg*(abs(r-3)+abs(f-3))*2
   for p in bits(win):
    pr,pf=RF(p);v+=sg*(14-abs(pr-r)-abs(pf-f))*3
 return -v if s else v
T={};N=[0];SN=set()
class X(Exception):pass
def tick():
 N[0]+=1
 if N[0]>28000:raise X
def Q(bm,bk,wm,wk,s,a,be,d):
 tick()
 a=max(a,ev(bm,bk,wm,wk,s))
 if a>=be:return be
 if d<=0:return a
 c=caps(bm,bk,wm,wk,s)
 if not c:return a
 c.sort(key=lambda x:-x[2])
 for p,nb,vv in c:
  x=-Q(nb[0],nb[1],nb[2],nb[3],1-s,-be,-a,d-1)
  if x>=be:return be
  if x>a:a=x
 return a
def S(bm,bk,wm,wk,s,d,a,be,pl):
 tick()
 if pl and (bm,bk,wm,wk) in SN:return 0
 if d<=0:return Q(bm,bk,wm,wk,s,a,be,6)
 k=(bm,bk,wm,wk,s);e=T.get(k);oa=a;bmv=None
 if e and e[0]>=d:
  ef,es,bmv=e[1],e[2],e[3]
  if ef==0:return es
  if ef==1:a=max(a,es)
  else:be=min(be,es)
  if a>=be:return es
 m=moves(bm,bk,wm,wk,s)
 if not m:return -100000+pl
 m.sort(key=lambda x:(x[0]!=bmv,-x[2]))
 best=-10**9
 for p,nb,vv in m:
  x=-S(nb[0],nb[1],nb[2],nb[3],1-s,d-1,-be,-a,pl+1)
  if x>best:best=x;bp=p
  if best>a:a=best
  if a>=be:break
 if len(T)>120000:T.clear()
 T[k]=(d,(best>=be)+(best<=oa)*2,best,bp)
 return best
def H(bm,bk,wm,wk,s):
 N[0]=0;cand=[("".join(F[RF(x)[1]]+str(RF(x)[0]+1)for x in p),nb) for p,nb,vv in moves(bm,bk,wm,wk,s)]
 if len(cand)<2:return cand[0][0]
 best=cand[0][0]
 for d in range(1,30):
  try:
   cb=None;al=-10**9
   for mv,nb in sorted(cand,key=lambda x:x[0]!=best):
    v=-S(nb[0],nb[1],nb[2],nb[3],1-s,d-1,-10**9,-al,1)
    if v>al:al=v;cb=mv
   best=cb
  except X:break
 return best
while True:
 g=call("/game",{})
 if g["status"]=="done":break
 SN.clear()
 while g["status"]=="your_move":
  t=g["position"].split();b=[0]*4
  for i,ch in enumerate(t[0]):
   if ch in "bBwW":b["bBwW".index(ch)]|=1<<i
  SN.add(tuple(b));mv=H(*b,0 if t[1]=="b" else 1)
  g=call("/move",{"game":g["game"],"move":mv})
