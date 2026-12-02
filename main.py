import os,json
from urllib.request import Request,urlopen
from urllib.error import HTTPError
D=[(-1,-1),(-1,1),(1,-1),(1,1)]
def nb(i,dr,df,k=1):
 r=i>>2;f=(i&3)*2+(r&1);r+=dr*k;f+=df*k
 return (r<<2)+((f-(r&1))>>1) if 0<=r<8 and 0<=f<8 else -1
S=[[nb(i,a,b) for a,b in D] for i in range(32)]
J=[[nb(i,a,b,2) for a,b in D] for i in range(32)]
R=[range(4),range(2),0,range(2,4),range(4)]
def jn(b,i,p,pa,ca,ou,s):
 a=0
 for d in R[p+2]:
  m=S[i][d];l=J[i][d]
  if l>=0 and not b[l] and b[m]*s<0:
   a=1;v=b[m];b[m]=0;pa.append(l);ca.append(m)
   if abs(p)==1 and ((s>0 and l>27) or (s<0 and l<4)):ou.append((tuple(pa),tuple(ca)))
   else:jn(b,l,p,pa,ca,ou,s)
   pa.pop();ca.pop();b[m]=v
 if not a and len(pa)>1:ou.append((tuple(pa),tuple(ca)))
def gen(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:
   b[i]=0;jn(b,i,p,[i],[],c,s);b[i]=p
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in R[p+2]:
    j=S[i][d]
    if j>=0 and not b[j]:m.append(((i,j),()))
 return m
def ap(b,m,s):
 q=b[:];pa,ca=m;p=q[pa[0]];q[pa[0]]=0
 for c in ca:q[c]=0
 l=pa[-1];q[l]=2*s if abs(p)==1 and ((s>0 and l>27) or (s<0 and l<4)) else p
 return q
def ev(b,s):
 t=0;n=0;ma=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i>>2;f=(i&3)*2+(r&1);g=1 if p>0 else -1
   if abs(p)==1:
    v=100+(r*6 if p>0 else (7-r)*6);ma+=g*100
    if 2<=f<=5:v+=4
    if (p>0 and r==0) or (p<0 and r==7):v+=8
    t+=g*v
   else:ma+=g*300;t+=g*(300+6*(2<=f<=5)+2*(r if p>0 else 7-r))
 return (t+ma*(24-n)//24)*s
N=0;BUD=12000;TT={};KL=[0]*64;H={}
X=Exception
def cv(m,b):return -sum(300 if abs(b[c])==2 else 100 for c in m[1])
def qs(b,s,a,be,pl,c):
 global N;N+=1
 if N>BUD:raise X
 if c>39:return 0
 v=ev(b,s)
 ms=gen(b,s)
 if not ms:return -99990+pl
 if not ms[0][1]:
  v+=2*len(ms)
  if v>=be:return be
  return max(a,v)
 if v>=be:return be
 if v>a:a=v
 ms.sort(key=lambda m:cv(m,b))
 for m in ms:
  v=-qs(ap(b,m,s),-s,-be,-a,pl+1,0 if m[1] else c+1)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl,c):
 global N;N+=1
 if N>BUD:raise X
 if c>39:return 0
 if d<=0:return qs(b,s,a,be,pl,c)
 k=(tuple(b),s,c);e=TT.get(k)
 if e and e[0]>=d and e[3]==0:return e[1]
 ms=gen(b,s)
 if not ms:return -99990+pl
 ms.sort(key=lambda m:(cv(m,b),-H.get(m,0)))
 if KL[pl]:
  try:ms.remove(KL[pl]);ms.insert(0,KL[pl])
  except:pass
 if e:
  try:ms.remove(e[2]);ms.insert(0,e[2])
  except:pass
 a0=a;best=-10**9;bm=ms[0]
 for m in ms:
  q=ap(b,m,s);n=0 if m[1] else c+1
  v=-sr(q,-s,d-1,-be,-a,pl+1,n)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not e or e[0]<=d:TT[k]=(d,best,bm,1)
   if not m[1]:KL[pl]=m;H[m]=H.get(m,0)+d*d
   return best
 if not e or e[0]<=d:TT[k]=(d,best,bm,0 if best>a0 else 2)
 return best
def best(b,s,c):
 global N
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 bm=ms[0]
 for d in range(1,13):
  N=0
  try:
   sc=-10**9
   for m in ms:
    v=-sr(ap(b,m,s),-s,d-1,-10**9,10**9,1,0 if m[1] else c+1)
    if v>sc:sc=v;bm=m
   ms.remove(bm);ms.insert(0,bm)
  except X:break
 return bm
def sq(i):
 r=i>>2;return chr(97+(i&3)*2+(r&1))+str(r+1)
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,d):
 q=Request(U+p,data=json.dumps(d).encode(),headers={"Content-Type":"application/json"},method="POST")
 try:
  with urlopen(q) as r:return json.load(r)
 except HTTPError as e:return json.load(e)
def play():
 while 1:
  g=post("/game",{})
  if g.get("status")=="done":return
  while g.get("status")=="your_move":
   t=g["position"].split();b=[0]*32
   for i,ch in enumerate(t[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
   s=1 if t[1]=="b" else -1
   try:m=best(b,s,int(t[2]))
   except Exception:m=None
   if m:mv="".join(sq(i) for i in m[0])
   elif g.get("legal_moves"):mv=g["legal_moves"][0]
   else:return
   h=post("/move",{"game":g["game"],"move":mv})
   if h.get("error"):
    lm=g.get("legal_moves") or []
    if lm:
     h=post("/move",{"game":g["game"],"move":lm[0]})
     if h.get("error"):return
    else:return
   g=h
  g=post("/game",{})
play()
