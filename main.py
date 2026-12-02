import json,os,sys,urllib.request as R
NM=[];ST=[-1]*128;JU=[-1]*128;PM=[0]*32;PK=[0]*32
for q in range(32):
 r,j=q//4,q%4;f=2*j+r%2;NM.append("abcdefgh"[f]+str(r+1));PM[q]=6*r+(6 if f in(3,4)and 2<=r<=5 else 0)+(8 if r==0 else 0)-(4 if f in(0,7)else 0);PK[q]=14-(abs(2*f-7)+abs(2*r-7))
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and(x+y)%2==0:ST[q*4+d]=x*4+(y-x%2)//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8 and(x+y)%2==0:JU[q*4+d]=x*4+(y-x%2)//2
W=[0]*4;S=Q=0;V=[];TT={};HI=[[0]*1024,[0]*1024];N=O=BUD=0
class A(Exception):pass
def J(a,q,k,f,l,oc,th,t,cr,mv):
 n=0
 for d in range(f,l+1):
  y=JU[q*4+d]
  if y<0 or(oc>>y)&1:continue
  m=ST[q*4+d]
  if not(th>>m)&1:continue
  n=1;t2=t|(1<<m)
  if not k and(cr>>y)&1:mv.append((a,y,t2,1))
  else:J(a,y,k,f,l,oc&~(1<<m),th&~(1<<m),t2,cr,mv)
 if not n and t:mv.append((a,q,t,0))
def G():
 o=2*S;u=W[o]|W[o+1];th=W[2-o]|W[3-o];kg=W[o+1];oc=u|th;cr=15<<28*(S^1);mv=[];w=u;ps=[]
 while w:
  b=w&-w;w-=b;q=b.bit_length()-1;k=(kg>>q)&1;ps.append((q,k,(0,3)if k else(2*S,1+2*S)))
 for q,k,(f,l) in ps:J(q,q,k,f,l,oc&~(1<<q),th,0,cr,mv)
 if mv:return mv
 for q,k,(f,l) in ps:
  for d in range(f,l+1):
   y=ST[q*4+d]
   if y>=0 and not(oc>>y)&1:mv.append((q,y,0,1 if(not k and(cr>>y)&1)else 0))
 return mv
def M(m):
 global S,Q
 a,y,t,c=m;o=2*S;k=(W[o+1]>>a)&1;W[o+k]^=1<<a;z=W[3-o]&t;W[3-o]&=~t;W[2-o]&=~t;W[o+(k or c)]|=1<<y;V.append((a,y,t,z,k,c,S,Q));Q=0 if t else Q+1;S^=1
def U():
 global S,Q
 a,y,t,z,k,c,s,q=V.pop();S=s;Q=q;o=2*s;W[o+(k or c)]&=~(1<<y);W[o+k]|=1<<a;W[2-o]|=t&~z;W[3-o]|=z
def E():
 a=p=n=0
 for j,(m,v,T)in enumerate(zip(W,(100,300,100,300),(PM,PK,PM,PK))):
  g=1-2*(j//2)
  while m:
   b=m&-m;m-=b;q=b.bit_length()-1;a+=g*v;p+=g*T[31-q if j>1 else q];n+=1
 s=a+p+a*(24-n)//96
 return s if S==0 else-s
def D(d,al,be,pl):
 global N
 N+=1
 if N>BUD:raise A
 if Q>=40:return 0
 K=W[0]|(W[1]<<32)|(W[2]<<64)|(W[3]<<96)|(S<<128)|(Q<<129);e=TT.get(K)
 if e and e[0]>=d and(e[1]==0 or(e[1]==1 and e[2]>=be)or(e[1]==2 and e[2]<=al)):return e[2]
 mv=G()
 if not mv:return-99999+pl
 if d<=0:
  st=E()
  if st>=be:return be
  if st>al:al=st
  if not mv[0][2] or pl>24:return al
  mv.sort(key=lambda m:-m[2].bit_count())
  for m in mv:
   M(m);s=-D(0,-be,-al,pl+1);U()
   if s>al:al=s
   if al>=be:break
  return al
 t=e[3] if e else None
 def o(m):
  if m==t:return 1<<20
  if m[2]:return 1000+m[2].bit_count()*64
  return HI[S][m[0]*32+m[1]]
 mv.sort(key=o,reverse=True)
 b=-10**9;bs=None;fl=2
 for m in mv:
  M(m);s=-D(d-1,-be,-al,pl+1);U()
  if s>b:b=s;bs=m
  if b>al:
   al=b;fl=0
   if not m[2]:HI[S][m[0]*32+m[1]]+=d*d
  if al>=be:
   fl=1;break
 if bs:
  if len(TT)>3e5:TT.clear()
  TT[K]=(d,fl,b,bs)
 return b
def T(d,f):
 mv=G();mv.sort(key=lambda m:(m!=f,-m[2].bit_count()));al=-10**9;bs=None
 for m in mv:
  M(m);s=-D(d-1,-10**9,-al,1);U()
  if s>al:al=s;bs=m
 return bs
def P(pos):
 global W,S,Q
 p,s,q=pos.split();W=[0]*4
 for i,ch in enumerate(p):
  if ch!=".":W["bBwW".index(ch)]|=1<<i
 S=s=="w";Q=int(q)
def X(t):
 q=[NM.index(t[i:i+2])for i in range(0,len(t),2)];c=0
 for a,b in zip(q,q[1:]):
  if abs(a-b)>6:c|=1<<(a+b+(a//4)%2)//2
 return(q[0],q[-1],c)
def C(pos,legal):
 global N,BUD,O
 P(pos);mv=G();best=mv[0]
 if len(mv)>1:
  BUD=15000+(24-(W[0]|W[1]|W[2]|W[3]).bit_count())*800
  BUD=min(BUD,8000 if O>2e7 else 12000 if O>1.4e7 else BUD)
  N=0
  for d in(2,4,6,8,10,12,14):
   try:best=T(d,best)
   except A:break
  O+=N;P(pos)
 return next((t for t in legal if X(t)==best[:3]),legal[0])
ENV=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
def H(p,b):
 q=R.Request(ENV+p,data=json.dumps(b).encode())
 try:
  with R.urlopen(q)as r:return json.load(r)
 except Exception:return{"status":"error"}
def main():
 while 1:
  g=H("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   h=H("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
   if h.get("status")=="error":h=H("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if h.get("status")=="error":sys.exit()
   g=h
if __name__=="__main__":main()
