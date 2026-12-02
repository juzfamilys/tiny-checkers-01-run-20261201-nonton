import os,sys,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','').rstrip('/')
R=[i//4+1 for i in range(32)]
F=[2*(i%4)+((i//4+1)%2==0) for i in range(32)]
def S(r,f):
 return (r-1)*4+(f-(r%2==0))//2 if 0<r<9 and -1<f<8 and (r+f)%2 else -1
def st(m):return ''.join(chr(97+F[i])+str(R[i]) for i in m)
Ns=[];Nj=[]
for i in range(32):
 a=[];c=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  s=S(R[i]+dr,F[i]+df)
  if s>=0:
   a.append((dr,s))
   l=S(R[i]+2*dr,F[i]+2*df)
   if l>=0:c.append((dr,s,l))
 Ns.append(a);Nj.append(c)
def md(a,c):return S((R[a]+R[c])//2,(F[a]+F[c])//2)
def jp(b,s,d,p,h,o):
 f=0
 for dr,t,l in Nj[s]:
  if abs(p)==1 and dr*d<0:continue
  if b[t]*d<0 and b[l]==0:
   f=1;q=b[t];b[t]=0;b[s]=0;b[l]=p
   if abs(p)==1 and (R[l]==8 if d>0 else R[l]==1):o.append(tuple(h+[l]))
   else:jp(b,l,d,p,h+[l],o)
   b[t]=q;b[s]=p;b[l]=0
 if not f and len(h)>1:o.append(tuple(h))
def cp(b,d):
 o=[]
 for s in range(32):
  if b[s]*d>0:jp(b,s,d,b[s],[s],o)
 return o
def qm(b,d):
 o=[]
 for s in range(32):
  if b[s]*d>0:
   for dr,t in Ns[s]:
    if abs(b[s])==1 and dr*d<0:continue
    if b[t]==0:o.append((s,t))
 return o
def gn(b,d):
 c=cp(b,d)
 return c if c else qm(b,d)
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p:
   v=100 if abs(p)==1 else 300
   if abs(p)==1:
    v+=(R[i]-1)*6 if p>0 else (8-R[i])*6
    if 2<=F[i]<=5:v+=6
    if R[i]==1 and p>0 or R[i]==8 and p<0:v+=8
   elif 2<=F[i]<=5 and 2<R[i]<7:v+=8
   t+=v if p>0 else -v
 return t
def ap(b,m,d):
 n=b[:];p=n[m[0]];n[m[0]]=0
 for a,c in zip(m,m[1:]):
  if R[c]-R[a] in(2,-2):n[md(a,c)]=0
 n[m[-1]]=p
 if abs(p)==1:
  if d>0 and R[m[-1]]==8:n[m[-1]]=2
  if d<0 and R[m[-1]]==1:n[m[-1]]=-2
 return n
TT={};H={};ND=[0];BG=15000
class AB(Exception):pass
def od(b,d,ms,tm):
 def k(m):
  if m==tm:return 9999
  if R[m[1]]-R[m[0]] in(2,-2):return 500+100*abs(b[md(m[0],m[1])])
  return H.get((d,m[0],m[1]),0)
 return sorted(ms,key=k,reverse=True)
def qs(b,d,al,be):
 ND[0]+=1
 if ND[0]>BG:raise AB
 ms=gn(b,d)
 if not ms:return -10000
 sp=d*ev(b)
 if sp>=be:return sp
 if sp>al:al=sp
 for m in ms:
  if R[m[1]]-R[m[0]] in(2,-2):
   v=-qs(ap(b,m,d),-d,-be,-al)
   if v>al:al=v
   if al>=be:break
 return al
def sr(b,d,dp,al,be):
 ND[0]+=1
 if ND[0]>BG:raise AB
 k=(tuple(b),d);e=TT.get(k)
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 ms=gn(b,d)
 if not ms:return -10000
 if dp<=0:return qs(b,d,al,be)
 ms=od(b,d,ms,e[3] if e else None)
 bv=-10**9;bm=None;fl=2
 for m in ms:
  v=-sr(ap(b,m,d),-d,dp-1,-be,-al)
  if v>bv:bv=v;bm=m
  if bv>al:al=bv;fl=0
  if al>=be:
   fl=1
   if R[m[1]]-R[m[0]] not in(2,-2):H[(d,m[0],m[1])]=H.get((d,m[0],m[1]),0)+dp*dp
   break
 TT[k]=(dp,bv,fl,bm)
 return bv
def rr(b,d,dp):
 e=TT.get((tuple(b),d));ms=od(b,d,gn(b,d),e[3] if e else None)
 bv=-10**9;bm=ms[0];al=-10**9
 for m in ms:
  v=-sr(ap(b,m,d),-d,dp-1,-10**9,-al)
  if v>bv:bv=v;bm=m
  if v>al:al=v
 return bv,bm
def ch(b,d,lm):
 ms=gn(b,d)
 if not ms:return lm[0]
 if set(st(m) for m in ms)!=set(lm):print('MISMATCH',file=sys.stderr)
 if len(ms)==1:return st(ms[0])
 bm=ms[0];bv=-10**9
 for dp in range(1,9):
  ND[0]=0
  try:v,bm=rr(b,d,dp)
  except AB:break
  bv=v
  if abs(bv)>9000:break
  if len(TT)>100000:TT.clear()
 return st(bm) if st(bm) in lm else lm[0]
def post(p,o):
 for _ in range(3):
  try:
   q=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
   with urllib.request.urlopen(q,timeout=30) as r:return json.load(r)
  except Exception:pass
 raise RuntimeError
def run():
 g=post('/game',{})
 while g.get('status')!='done':
  if g.get('status')=='your_move':
   ps=g['position'].split(' ')
   b=[{'b':1,'B':2,'w':-1,'W':-2}.get(c,0) for c in ps[0]]
   d=1 if ps[1]=='b' else -1
   mv=ch(b,d,g['legal_moves'])
   print(g['game'],g['plies'],mv,ND[0],file=sys.stderr)
   try:g=post('/move',{'game':g['game'],'move':mv})
   except Exception:g=post('/game',{})
  else:g=post('/game',{})
 print('done',g,file=sys.stderr)
run()
