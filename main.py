import json,os,sys,urllib.request,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
def p(P,B={}):
 r=urllib.request.Request(E+P,data=json.dumps(B).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as s:return json.load(s)
 except urllib.error.HTTPError as e:sys.exit(f"{P}: {e.code}")
def si(n):
 r=int(n[1])-1;f=F.index(n[0]);return r*4+(f-(r%2))//2
def st(i,d):
 r,k=divmod(i,4);nf=k*2+r%2+[-1,1,-1,1][d];nr=r+[1,1,-1,-1][d]
 return -1 if not(0<=nr<8 and 0<=nf<8)or(nr+nf)%2 else nr*4+(nf-nr%2)//2
def jp(i,d):
 m=st(i,d);return -1 if m<0 else st(m,d)
def ap(bd,mv,t):
 ps=[mv[i:i+2]for i in range(0,len(mv),2)];bd=list(bd);c=si(ps[0]);pc=bd[c];bd[c]=0
 for k in range(1,len(ps)):
  n=si(ps[k])
  if abs(c//4-n//4)==2:
   for d in range(4):
    if jp(c,d)==n:bd[st(c,d)]=0;break
  c=n
 r=c//4
 if t=="b" and r==7 and pc==1:pc=2
 if t=="w" and r==0 and pc==3:pc=4
 bd[c]=pc;return bd
def ev(bd):
 s=0
 for i,c in enumerate(bd):
  if c:
   v=130 if c%2==0 else 100
   r=i//4
   if c<3:v+=r*2
   else:v+=(7-r)*2
   f=(i%4*2+i%2)
   if 2<=f<=5:v+=3
   s+=v if c<3 else -v
 return s
def gn(bd,t):
 c=[];s=[];md=[0,1] if t=="b"else [2,3]
 for i in range(32):
  pc=bd[i]
  if not pc or (pc<3)!=(t=="b"):continue
  for d in ([0,1,2,3] if pc>2 else md):
   m=st(i,d)
   if m<0:continue
   j=jp(i,d)
   if j>=0 and not bd[j] and bd[m] and (bd[m]<3)!=(t=="b"):c.append((i,j,d))
   elif not pc>2 and not bd[m]:s.append((i,m,d))
 if c:return c
 return [(a,b,d)for a,b,d in s]
def ne(bd,t,D,a,b):
 if D==0:return ev(bd)if t=="b"else-ev(bd)
 c=gn(bd,t)
 if not c:return-9000 if t=="b"else 9000
 m=-99999
 for i,j,d in c:
  nb=ap(bd,f"{F[(i%4*2+i//4%2)]}{i//4+1}{F[(j%4*2+j//4%2)]}{j//4+1}",t)
  v=-ne(nb,"w" if t=="b"else"b",D-1,-b,-a)
  if v>=b:return v
  m=max(m,v);a=max(a,v)
 return m
def ch(bd,t,lg):
 bx=None;ba=-99999;bb=99999
 for mv in lg:
  nb=ap(bd,mv,t)
  v=-ne(nb,"w" if t=="b"else"b",3,-bb,-ba)
  if v>ba:ba=v;bx=mv
 return bx
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  ps=g["position"].split();bd=[0]*32
  for k,c in enumerate(ps[0]):
   if c=="b":bd[k]=1
   elif c=="B":bd[k]=2
   elif c=="w":bd[k]=3
   elif c=="W":bd[k]=4
  t=ps[1]
  mv=ch(bd,t,g["legal_moves"])
  if not mv:p("/resign",{"game":g["game"]});break
  g=p("/move",{"game":g["game"],"move":mv})