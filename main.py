import os,json,urllib.request as R
E=os.environ["MAKEFUN_ENV_URL"]
XY=[(2*(i%4)+(i//4&1),i//4) for i in range(32)]
NM=[chr(97+x)+str(y+1) for x,y in XY]
MIR=[(7-y)*4+(x-((7-y)&1))//2 for x,y in XY]
MB=[5*y+(12*(y==6) or 3*(y==0))+3*(1<x<6) for x,y in XY]
KB=[8-abs(2*x-7)//2-abs(2*y-7)//2 for x,y in XY]
VT=([100+v for v in MB],[280+v for v in KB],[-100-MB[MIR[i]] for i in range(32)],[-280-v for v in KB])
F=0xFFFFFFFF;EV=0x0F0F0F0F;OD=0xF0F0F0F0;AF=0x01010101;HF=0x80808080
def UL(x): return ((x&EV&~AF)<<3|(x&OD&~AF)<<4)&F
def UR(x): return ((x&EV&~HF)<<4|(x&OD&~HF)<<5)&F
def DL(x): return (x&EV&~AF)>>5|(x&OD&~AF)>>4
def DR(x): return (x&EV&~HF)>>4|(x&OD&~HF)>>3
ALL=(UL,UR,DL,DR)
PR=((UL,DR),(UR,DL),(DL,UR),(DR,UL))
def bits(x):
 while x:
  b=x&-x;yield b;x^=b
def sq(b): return b.bit_length()-1
def jf(L,side,bit,king,path,cm,ck,out):
 o=2-2*side;i=2*side+king
 em=~(L[0]|L[1]|L[2]|L[3])&F
 for D in (ALL if king else (UL,UR) if side==0 else (DL,DR)):
  mid=D(bit)&(L[o]|L[o+1]);land=D(mid)&em
  if not land: continue
  L[i]^=bit|land
  w=1 if mid&L[o+1] else 0
  L[o+w]^=mid;nm,nk=(cm,ck|mid) if w else (cm|mid,ck)
  cw=not king and (land>>28 if side==0 else land&15);np=path+[sq(land)];n=len(out)
  if not cw: jf(L,side,land,king,np,nm,nk,out)
  if len(out)==n: out.append((np,nm,nk,king,1 if cw else 0))
  L[i]^=bit|land
  L[o+w]|=mid
def M(L,side):
 out=[];o=2-2*side
 en=L[o]|L[o+1];em=~(L[0]|L[1]|L[2]|L[3])&F
 men,kings=L[2*side:2*side+2]
 prs=PR if side==0 else (PR[2],PR[3],PR[0],PR[1])
 src=0
 for (D,I),pp in zip(prs,(men|kings,)*2+(kings,)*2): src|=I(I(D(D(pp)&en)&em)&en)
 for bit in bits(src&(men|kings)):
  jf(L,side,bit,1 if bit&kings else 0,[sq(bit)],0,0,out)
 if out: return out
 qui=[]
 for king,pp,ps in ((0,men,prs[:2]),(1,kings,PR)):
  for D,I in ps:
   for t in bits(D(pp)&em):
    qui.append(([sq(I(t)),sq(t)],0,0,king,not king and (t>>28 if side==0 else t&15)))
 return qui
def au(L,side,m,u):
 p,cm,ck,king,crown=m
 s=1<<p[0];d=1<<p[-1];i=2*side+king;o=2-2*side
 if crown: L[i]^=s;L[i+1]^=d
 else: L[i]^=s|d
 if u: L[o]|=cm;L[o+1]|=ck
 else: L[o]&=~cm;L[o+1]&=~ck
def ev(L):
 return sum(t[sq(bit)] for i,t in enumerate(VT) for bit in bits(L[i]))
TT={};ND=[0];TOT=[0];BUD=30000
TO=Exception
def O(ms,ttm):
 return sorted(ms,key=lambda m:-(m[1].bit_count()+3*m[2].bit_count()+10**7*(m==ttm)))
def S(L,side,dep,a,b,nc,ply):
 ND[0]+=1
 if ND[0]>BUD: raise TO
 if nc>=40: return 0
 ms=M(L,side)
 if not ms: return -99999+ply
 cap=bool(ms[0][1]|ms[0][2])
 if dep<=0 and not cap:
  return ev(L) if side==0 else -ev(L)
 key=(*L,side)
 hit=TT.get(key);ttm=None
 if hit and hit[0]>=dep:
  v,f,ttm=hit[1:]
  if f==0: return v
  a,b=(max(a,v),b) if f==1 else (a,min(b,v))
  if a>=b: return v
 a0=a;best=-10**9;bm=None
 if len(ms)>1: ms=O(ms,ttm)
 for m in ms:
  nd=dep-1 if not cap or dep>0 else 0
  ncc=0 if m[1]|m[2] else nc+1
  au(L,side,m,0)
  v=-S(L,1-side,nd,-b,-a,ncc,ply+1)
  au(L,side,m,1)
  if v>best: best,bm=v,m
  if v>a:
   a=v
   if a>=b: break
 TT[key]=(dep,best,0 if a0<best<b else 2 if best<=a0 else 1,bm)
 return best
def C(L,side,nc,legal):
 global BUD
 ms=M(L,side)
 if not ms: return legal[0]
 BUD=21000-550*sum(map(int.bit_count,L))
 if TOT[0]>6500000: BUD=4500
 ND[0]=0;chosen=ms[0]
 try:
  for dep in range(1,40):
   a=-10**9;cur=None
   for m in O(ms,chosen):
    au(L,side,m,0)
    v=-S(L,1-side,dep-1,-10**9,-a,0 if m[1]|m[2] else nc+1,1)
    au(L,side,m,1)
    if v>a: a,cur=v,m
   chosen=cur or chosen
 except TO: pass
 TOT[0]+=ND[0]
 s="".join(NM[q] for q in chosen[0])
 return s if s in legal else legal[0]
def P(r,o):
 q=R.Request(E+r,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 return json.loads(R.urlopen(q).read())
while 1:
 st=P("/game",{})
 if st["status"]=="done": break
 while st["status"]=="your_move":
  ps=st["position"].split()
  B=[0,0,0,0]
  for i,c in enumerate(ps[0]): B["bBwW".find(c)]|=(1<<i)*(c!=".")
  lm=st["legal_moves"]
  mv=C(B,ps[1]=="w",int(ps[2]),lm)
  try: st=P("/move",{"game":st["game"],"move":mv})
  except Exception: st=P("/move",{"game":st["game"],"move":lm[0]})
