import os,json,urllib.request as R
E=os.environ["MAKEFUN_ENV_URL"]
XY=[(2*(i%4)+(i//4&1),i//4) for i in range(32)]
NM=[chr(97+x)+str(y+1) for x,y in XY]
MIR=[(7-y)*4+(x-((7-y)&1))//2 for x,y in XY]
_w=[int(x) for x in '41,55,54,63,74,99,103,42,29,42,52,53,62,41,46,34,2,2,14,16,22,24,14,10,4,8,27,25,22,23,-1,-6'.split(',')]
MR,MF,KR,KF=_w[0:8],_w[8:16],_w[16:24],_w[24:32]
VT=([100+MR[y]+MF[x] for x,y in XY],[311+KR[y]+KF[x] for x,y in XY],[-100-MR[XY[MIR[i]][1]]-MF[XY[MIR[i]][0]] for i in range(32)],[-346-KR[XY[i][1]]-KF[XY[i][0]] for i in range(32)])
VT0,VT1,VT2,VT3=VT
F=0xFFFFFFFF;EV=0x0F0F0F0F;OD=0xF0F0F0F0;AF=0x01010101;HF=0x80808080
def UL(x): return ((x&EV&~AF)<<3|(x&OD&~AF)<<4)&F
def UR(x): return ((x&EV&~HF)<<4|(x&OD&~HF)<<5)&F
def DL(x): return (x&EV&~AF)>>5|(x&OD&~AF)>>4
def DR(x): return (x&EV&~HF)>>4|(x&OD&~HF)>>3
ALL=(UL,UR,DL,DR)
PR=((UL,DR),(UR,DL),(DL,UR),(DR,UL))
def IDX(x,y): return y*4+(x-(y&1))//2
def _jm(dy):
 out=[]
 for x,y in XY:
  lst=[]
  for dx in (-2,2):
   lx,ly=x+dx,y+2*dy
   if 0<=lx<8 and 0<=ly<8: lst.append((IDX(x+dx//2,y+dy),IDX(lx,ly)))
  out.append(lst)
 return out
JUP=_jm(1);JDN=_jm(-1)
JK=[JUP[i]+JDN[i] for i in range(32)]
JM=(JUP,JDN)
def _corr(up):
 out=[]
 for x,y in XY:
  m=0
  for j,(a,b) in enumerate(XY):
   if (b-y if up else y-b)>0 and abs(a-x)<=(b-y if up else y-b): m|=1<<j
  out.append(m)
 return out
CB=_corr(1);CW=_corr(0)
YS=[y for x,y in XY]
A1=EV&~AF;A2=OD&~AF;A3=EV&~HF;A4=OD&~HF
def _bk(fn):
 out=[0]*32
 for s in range(32):
  t=fn(1<<s)
  if t: out[t.bit_length()-1]=s
 return out
BUL=_bk(UL);BUR=_bk(UR);BDL=_bk(DL);BDR=_bk(DR)
QML=[BUL[t]|t<<6|(8192 if t>=28 else 0) for t in range(32)]
QMR=[BUR[t]|t<<6|(8192 if t>=28 else 0) for t in range(32)]
QWL=[BDL[t]|t<<6|(8192 if t<4 else 0) for t in range(32)]
QWR=[BDR[t]|t<<6|(8192 if t<4 else 0) for t in range(32)]
QKL=[BUL[t]|t<<6|4096 for t in range(32)]
QKR=[BUR[t]|t<<6|4096 for t in range(32)]
QKD=[BDL[t]|t<<6|4096 for t in range(32)]
QKE=[BDR[t]|t<<6|4096 for t in range(32)]
ABM=sum(1<<i for i in range(32) if YS[i]>=3);AWM=sum(1<<i for i in range(32) if YS[i]<=4)
def jf(L,side,sq,king,cm,ck,out,s0):
 o=2-2*side;i=2*side+king
 bit=1<<sq
 em=~(L[0]|L[1]|L[2]|L[3])&F
 en=L[o]|L[o+1]
 for msq,lsq in (JK[sq] if king else JM[side][sq]):
  mb=1<<msq
  if en&mb:
   lb=1<<lsq
   if em&lb:
    w=1 if L[o+1]&mb else 0
    L[i]^=bit|lb;L[o+w]^=mb
    nm,nk=(cm,ck|mb) if w else (cm|mb,ck)
    cw=not king and (lsq>=28 if side==0 else lsq<4)
    n=len(out)
    if not cw: jf(L,side,lsq,king,nm,nk,out,s0)
    if len(out)==n: out.append((s0|lsq<<6|king<<12|(1 if cw else 0)<<13,nm,nk))
    L[i]^=bit|lb;L[o+w]|=mb
def _cap(L,side,out):
 o=2-2*side;i0=2*side
 en=L[o]|L[o+1];em=~(L[0]|L[1]|L[2]|L[3])&F
 men,kings=L[i0:i0+2]
 pp=men|kings
 while pp:
  b=pp&-pp;pp^=b;s0=b.bit_length()-1
  king=1 if b&kings else 0;i=i0+king
  for msq,lsq in (JK[s0] if king else JM[side][s0]):
   mb=1<<msq
   if en&mb:
    lb=1<<lsq
    if em&lb:
     w=1 if L[o+1]&mb else 0
     L[i]^=b|lb;L[o+w]^=mb
     nm,nk=(0,mb) if w else (mb,0)
     cw=not king and (lsq>=28 if side==0 else lsq<4)
     n=len(out)
     if not cw: jf(L,side,lsq,king,nm,nk,out,s0)
     if len(out)==n: out.append((s0|lsq<<6|king<<12|(1 if cw else 0)<<13,nm,nk))
     L[i]^=b|lb;L[o+w]|=mb
def Mc(L,side):
 out=[];_cap(L,side,out);return out
def hq(L,side):
 i0=2*side;em=~(L[0]|L[1]|L[2]|L[3])&F
 men,kings=L[i0:i0+2]
 if side==0:
  return bool(((((men&A1)<<3|(men&A2)<<4)&F)|(((men&A3)<<4|(men&A4)<<5)&F)|(((kings&A1)<<3|(kings&A2)<<4)&F)|(((kings&A3)<<4|(kings&A4)<<5)&F)|((kings&A1)>>5|(kings&A2)>>4)|((kings&A3)>>4|(kings&A4)>>3))&em)
 return bool((((((men&A1)>>5|(men&A2)>>4)|((men&A3)>>4|(men&A4)>>3))&em)|(((kings&A1)<<3|(kings&A2)<<4)&F)|(((kings&A3)<<4|(kings&A4)<<5)&F)|((kings&A1)>>5|(kings&A2)>>4)|((kings&A3)>>4|(kings&A4)>>3))&em)
def M(L,side):
 o=2-2*side;i0=2*side
 em=~(L[0]|L[1]|L[2]|L[3])&F
 men,kings=L[i0:i0+2]
 out=[];_cap(L,side,out)
 if out: return out
 qui=[]
 if side==0:
  tg=(((men&A1)<<3|(men&A2)<<4)&F)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QML[t],0,0))
  tg=(((men&A3)<<4|(men&A4)<<5)&F)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QMR[t],0,0))
  tg=(((kings&A1)<<3|(kings&A2)<<4)&F)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKL[t],0,0))
  tg=(((kings&A3)<<4|(kings&A4)<<5)&F)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKR[t],0,0))
  tg=((kings&A1)>>5|(kings&A2)>>4)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKD[t],0,0))
  tg=((kings&A3)>>4|(kings&A4)>>3)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKE[t],0,0))
 else:
  tg=((men&A1)>>5|(men&A2)>>4)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QWL[t],0,0))
  tg=((men&A3)>>4|(men&A4)>>3)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QWR[t],0,0))
  tg=(((kings&A1)<<3|(kings&A2)<<4)&F)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKL[t],0,0))
  tg=(((kings&A3)<<4|(kings&A4)<<5)&F)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKR[t],0,0))
  tg=((kings&A1)>>5|(kings&A2)>>4)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKD[t],0,0))
  tg=((kings&A3)>>4|(kings&A4)>>3)&em
  while tg: tb=tg&-tg;tg^=tb;t=tb.bit_length()-1;qui.append((QKE[t],0,0))
 return qui
ES=[0]
def au(L,side,m,u):
 code,cm,ck=m
 s0=code&63;s1=(code>>6)&63;i=2*side+((code>>12)&1);o=2-2*side
 sb=1<<s0;db=1<<s1
 if code&8192:
  dv=VT[i+1][s1]-VT[i][s0];L[i]^=sb;L[i+1]^=db
 else:
  dv=VT[i][s1]-VT[i][s0];L[i]^=sb|db
 if cm|ck:
  x=cm;t=VT[o]
  while x: b=x&-x;dv-=t[b.bit_length()-1];x^=b
  x=ck;t=VT[o+1]
  while x: b=x&-x;dv-=t[b.bit_length()-1];x^=b
 if u: L[o]|=cm;L[o+1]|=ck;ES[0]-=dv
 else: L[o]&=~cm;L[o+1]&=~ck;ES[0]+=dv
def psum(L):
 v=0
 for x,t in ((L[0],VT0),(L[1],VT1),(L[2],VT2),(L[3],VT3)):
  while x: b=x&-x;v+=t[b.bit_length()-1];x^=b
 return v
def ev(L,nc):
 bm,bk,wm,wk=L
 em=~(bm|bk|wm|wk)&F
 x=bm|bk
 mb=(((((x&A1)<<3|(x&A2)<<4)&F)|(((x&A3)<<4|(x&A4)<<5)&F)|((bk&A1)>>5|(bk&A2)>>4)|((bk&A3)>>4|(bk&A4)>>3))&em).bit_count()
 x=wm|wk
 mw=((((x&A1)>>5|(x&A2)>>4)|((x&A3)>>4|(x&A4)>>3)|(((wk&A1)<<3|(wk&A2)<<4)&F)|(((wk&A3)<<4|(wk&A4)<<5)&F))&em).bit_count()
 v=ES[0]+4*(mb-mw)
 x=bm&ABM
 while x:
  b=x&-x;x^=b;i=b.bit_length()-1
  if not CB[i]&wm: v+=11*YS[i]
 x=wm&AWM
 while x:
  b=x&-x;x^=b;i=b.bit_length()-1;y=YS[i]
  if not CW[i]&bm: v-=11*(7-y)
 v+=22*((bm&15).bit_count()-(wm>>28).bit_count())
 if not bm and not wm:
  nb=bk.bit_count();nw=wk.bit_count()
  if nw==1 and nb>=2: v+=1500*(40-nc)//40
  elif nb==1 and nw>=2: v-=1500*(40-nc)//40
 return v
TT={};ND=[0];TOT=[0];GN=[0];LG=[None];BUD=20000;KIL={};HIST={}
TO=Exception
INF=10**9
def ORD(ms,ttm,ply,side):
 if len(ms)<=1: return ms
 kl=KIL.get(ply,());hs=side<<13;hg=HIST.get
 scs=[]
 ap=scs.append
 for m in ms:
  if m==ttm: ap(1<<50);continue
  cm,ck=m[1],m[2]
  if cm|ck: ap(1000000000+ck.bit_count()*16+cm.bit_count());continue
  k=m[0]&8191
  if k in kl: ap(10000000);continue
  ap(hg(hs|k,0))
 idx=sorted(range(len(ms)),key=scs.__getitem__,reverse=True)
 return [ms[i] for i in idx]
def S(L,side,dep,a,b,nc,ply):
 _M,_au,_tg,_ev,_Mc,_hq=M,au,TT.get,ev,Mc,hq
 ND[0]+=1
 if ND[0]>BUD: raise TO
 if nc>=40: return 0
 key=L[0]|L[1]<<32|L[2]<<64|L[3]<<96|side<<128;ttm=None
 if dep>0:
  hit=_tg(key)
  if hit:
   ttm=hit[3]
   if hit[0]>=dep:
    v,f=hit[1],hit[2]
    if f==0: return v
    if f==1: a=max(a,v)
    else: b=min(b,v)
    if a>=b: return v
 if dep<=0:
  ms=_Mc(L,side)
  if not ms:
   if not _hq(L,side): return -100000+ply
   v=_ev(L,nc);return v+14 if side==0 else 14-v
 else:
  ms=_M(L,side)
  if not ms: return -100000+ply
 a0=a;best=-INF;bm=None
 ms=ORD(ms,ttm,ply,side)
 se=None
 for i,m in enumerate(ms):
  code=m[0];quiet=not (m[1]|m[2]);ncc=0 if not quiet else nc+1
  nd=dep-1 if dep>0 else 0
  if i and quiet and not code&8192 and 1<=dep<=2 and best>-90000:
   if se is None:
    sv=_ev(L,nc);se=sv+14 if side==0 else 14-sv
   if se+(170 if dep==1 else 340)<=a: continue
  _au(L,side,m,0)
  if i==0: v=-S(L,1-side,nd,-b,-a,ncc,ply+1)
  else:
   r=1+(i>=9) if quiet and dep>=3 and i>=3 else 0
   v=-S(L,1-side,nd-r,-a-1,-a,ncc,ply+1)
   if r and v>a: v=-S(L,1-side,nd,-a-1,-a,ncc,ply+1)
   if a<v<b: v=-S(L,1-side,nd,-b,-a,ncc,ply+1)
  _au(L,side,m,1)
  if v>best: best,bm=v,m
  if v>a:
   a=v
   if a>=b:
    if quiet:
     k=code&8191;kl=KIL.setdefault(ply,[])
     if k not in kl: kl.insert(0,k);del kl[2:]
     HIST[(side<<13)|k]=HIST.get((side<<13)|k,0)+dep*dep
    break
 TT[key]=(dep,best,0 if a0<best<b else 2 if best<=a0 else 1,bm)
 return best
def PATH(L,side,m):
 code,cm,ck=m
 s0=code&63;s1=(code>>6)&63;king=(code>>12)&1
 if not (cm|ck): return NM[s0]+NM[s1]
 B=list(L);o=2-2*side;i=2*side+king
 path=[s0]
 def rec(sq,rem):
  if not rem: return sq==s1
  for msq,lsq in (JK[sq] if king else JM[side][sq]):
   mb=1<<msq;lb=1<<lsq
   if rem&mb and not (B[0]|B[1]|B[2]|B[3])&lb:
    w=1 if B[o+1]&mb else 0
    B[i]^=(1<<sq)|lb;B[o+w]^=mb;path.append(lsq)
    if rec(lsq,rem^mb): return True
    path.pop();B[i]^=(1<<sq)|lb;B[o+w]|=mb
  return False
 rec(s0,cm|ck)
 return "".join(NM[q] for q in path)
def C(L,side,nc,legal):
 global BUD
 ms=M(L,side)
 if not ms: return legal[0]
 if len(ms)==1:
  s=PATH(L,side,ms[0]);return s if s in legal else legal[0]
 BUD=min(56000,56000-1500*sum(map(int.bit_count,L)))
 if TOT[0]>5000000: BUD=BUD*3//4
 if TOT[0]>9000000: BUD=BUD//2
 if TOT[0]>13000000: BUD=min(BUD,14000)
 if TOT[0]>17000000: BUD=min(BUD,6000)
 ES[0]=psum(L)
 ND[0]=0;chosen=ms[0]
 try:
  for dep in range(1,64):
   a=-INF;cur=None
   for i,m in enumerate(ORD(ms,chosen,0,side)):
    ncc=0 if (m[1]|m[2]) else nc+1
    au(L,side,m,0)
    if i==0: v=-S(L,1-side,dep-1,-INF,-a,ncc,1)
    else:
     v=-S(L,1-side,dep-1,-a-1,-a,ncc,1)
     if a<v: v=-S(L,1-side,dep-1,-INF,-a,ncc,1)
    au(L,side,m,1)
    if v>a: a,cur=v,m
   if cur: chosen=cur
 except TO: pass
 TOT[0]+=ND[0];GN[0]+=ND[0]
 s=PATH(L,side,chosen)
 return s if s in legal else legal[0]
def P(r,o):
 q=R.Request(E+r,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 return json.loads(R.urlopen(q).read())
while 1:
 st=P("/game",{})
 if st.get("game")!=LG[0]: LG[0]=st.get("game");GN[0]=0
 if st["status"]=="done": break
 while st["status"]=="your_move":
  ps=st["position"].split()
  B=[0,0,0,0]
  for i,c in enumerate(ps[0]): B["bBwW".find(c)]|=(1<<i)*(c!=".")
  lm=st["legal_moves"]
  mv=C(B,ps[1]=="w",int(ps[2]),lm)
  try: st=P("/move",{"game":st["game"],"move":mv})
  except Exception: st=P("/move",{"game":st["game"],"move":lm[0]})
