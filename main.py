import os,json,urllib.request as R
E=os.environ["MAKEFUN_ENV_URL"]
XY=[(2*(i%4)+(i//4&1),i//4) for i in range(32)]
NM=[chr(97+x)+str(y+1) for x,y in XY]
def ID(x,y):
 return y*4+(x-(y&1))//2 if 0<=x<8 and 0<=y<8 else -1
D=((1,1),(-1,1),(1,-1),(-1,-1))
NB=[[ID(x+a,y+b) for a,b in D] for x,y in XY]
JB=[[ID(x+2*a,y+2*b) for a,b in D] for x,y in XY]
MIR=[ID(x,7-y) for x,y in XY]
MB=[5*y+(12 if y==6 else 3 if y==0 else 0)+(3 if 2<=x<=5 else 0) for x,y in XY]
KB=[8-abs(2*x-7)//2-abs(2*y-7)//2 for x,y in XY]
VAL=(0,100,300,100,300)
def caps(B,s,path,cp,out):
 x=B[s];foe=(3,4) if x<3 else (1,2)
 dirs=(0,1) if x==1 else (2,3) if x==3 else (0,1,2,3)
 for d in dirs:
  n=NB[s][d];l=JB[s][d]
  if n>=0 and l>=0 and B[n] in foe and not B[l]:
   v=B[n];B[n]=0;B[s]=0;B[l]=x
   if (x==1 and l>27) or (x==3 and l<4): out.append((path+[l],cp+[n]))
   else:
    m=len(out);caps(B,l,path+[l],cp+[n],out)
    if len(out)==m: out.append((path+[l],cp+[n]))
   B[n]=v;B[s]=x;B[l]=0
def moves(B,side):
 own=(1,2) if side==0 else (3,4);out=[]
 for s in range(32):
  if B[s] in own: caps(B,s,[s],[],out)
 if out: return out
 for s in range(32):
  x=B[s]
  if x in own:
   for d in ((0,1) if x==1 else (2,3) if x==3 else (0,1,2,3)):
    n=NB[s][d]
    if n>=0 and not B[n]: out.append(([s,n],[]))
 return out
def do(B,m):
 p,cp=m;x=B[p[0]];vs=[B[c] for c in cp]
 for c in cp: B[c]=0
 B[p[0]]=0
 B[p[-1]]=2 if x==1 and p[-1]>27 else 4 if x==3 and p[-1]<4 else x
 return x,vs
def undo(B,m,st):
 p,cp=m;x,vs=st;B[p[-1]]=0;B[p[0]]=x
 for c,v in zip(cp,vs): B[c]=v
def ev(B):
 s=0
 for i,x in enumerate(B):
  if x==1: s+=100+MB[i]
  elif x==2: s+=280+KB[i]
  elif x==3: s-=100+MB[MIR[i]]
  elif x==4: s-=280+KB[i]
 return s
TT={};ND=[0];BUD=12000;KL={}
class TO(Exception): pass
def order(B,ms,ttm,kl=None):
 def k(m):
  v=sum(VAL[B[c]] for c in m[1])*4
  if m==ttm: v+=10**7
  elif kl and m in kl: v+=5000
  elif not m[1] and ((B[m[0][0]]==1 and m[0][-1]>27) or (B[m[0][0]]==3 and m[0][-1]<4)): v+=60
  return -v
 return sorted(ms,key=k)
def S(B,side,dep,a,b,nc,ply):
 ND[0]+=1
 if ND[0]>BUD: raise TO
 if nc>=40: return 0
 ms=moves(B,side)
 if not ms: return -99999+ply
 cap=bool(ms[0][1])
 if dep<=0 and not cap:
  s=ev(B);return s if side==0 else -s
 key=(bytes(B),side)
 hit=TT.get(key);ttm=None
 if hit and hit[0]>=dep:
  v,f,ttm=hit[1],hit[2],hit[3]
  if f==0: return v
  if f==1: a=max(a,v)
  else: b=min(b,v)
  if a>=b: return v
 a0=a;best=-10**9;bm=None;first=True
 for m in order(B,ms,ttm,KL.get(ply)):
  st=do(B,m)
  nd=dep-1 if not cap or dep>0 else 0
  ncc=0 if m[1] else nc+1
  if first:
   v=-S(B,1-side,nd,-b,-a,ncc,ply+1);first=False
  else:
   v=-S(B,1-side,nd,-a-1,-a,ncc,ply+1)
   if a<v<b: v=-S(B,1-side,nd,-b,-a,ncc,ply+1)
  undo(B,m,st)
  if v>best: best,bm=v,m
  if v>a:
   a=v
   if a>=b:
    if not m[1]:
     kk=KL.setdefault(ply,[])
     if m not in kk: kk.insert(0,m);del kk[2:]
    break
 TT[key]=(dep,best,0 if a0<best<b else 1 if best<=a0 else 2,bm)
 return best
def choose(B,side,nc,legal):
 ms=moves(B,side)
 ND[0]=0;KL.clear();chosen=ms[0]
 try:
  for dep in range(1,40):
   a=-10**9;cur=None
   for m in order(B,ms,chosen):
    st=do(B,m)
    v=-S(B,1-side,dep-1,-10**9,-a,0 if m[1] else nc+1,1)
    undo(B,m,st)
    if v>a: a,cur=v,m
   if cur: chosen=cur
 except TO: pass
 s="".join(NM[q] for q in chosen[0])
 return s if s in legal else legal[0]
def post(route,obj):
 q=R.Request(E+route,data=json.dumps(obj).encode(),headers={"Content-Type":"application/json"})
 return json.loads(R.urlopen(q).read())
while True:
 st=post("/game",{})
 if st.get("status")=="done": break
 while st.get("status")=="your_move":
  ps=st["position"].split()
  B=[{".":0,"b":1,"B":2,"w":3,"W":4}[c] for c in ps[0]]
  side=0 if ps[1]=="b" else 1
  mv=choose(B,side,int(ps[2]),st["legal_moves"])
  try: st=post("/move",{"game":st["game"],"move":mv})
  except Exception: st=post("/move",{"game":st["game"],"move":st["legal_moves"][0]})
