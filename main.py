import json,os,urllib.request as R
D=(1,1),(1,-1),(-1,1),(-1,-1)
ST=[];JP=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);s=[];j=[]
 for x,y in D:
  p,q=r+x,f+y
  if 0<=p<8 and 0<=q<8:
   m=p*4+(q-(p&1))//2;s.append(m);p,q=r+2*x,f+2*y
   if 0<=p<8 and 0<=q<8:j.append((m,p*4+(q-(p&1))//2))
 ST.append(s);JP.append(j)
Z=lambda s:[int(c,36)for c in s]
MP=Z("8448466458856aa68cc8cggckqqk0000");KP=Z("0240264026846a8448a6486204620420")
KV=300;MV=(0,100,KV,-100,-KV)
A=[100+x for x in MP];K=[KV+x for x in KP]
CT=[0]*32,A,K,[-x for x in A[::-1]],[-x for x in K[::-1]]
B=[0]*32;SC=MT=NP=0;I=10**9
CR=lambda v,b:(v==1 and b>27) or (v==3 and b<4)
FW=lambda v,a,b:v in (2,4) or (b>a)==(v==1)
def cf(i,v,fo,pa,ta,o):
 g=0
 for m,l in JP[i]:
  if B[m] in fo and not B[l] and FW(v,i,l):
   g=1;c=B[m];B[m]=0;B[i]=0;B[l]=v
   if CR(v,l):o.append((pa+(l,),ta+(m,)))
   else:cf(l,v,fo,pa+(l,),ta+(m,),o)
   B[m]=c;B[i]=v;B[l]=0
 if not g and ta:o.append((pa,ta))
def gc(sd):
 o=[];ow=(1,2) if sd==0 else (3,4);fo=(3,4) if sd==0 else (1,2)
 for i in range(32):
  v=B[i]
  if v in ow:cf(i,v,fo,(i,),(),o)
 return o
def gq(sd):
 o=[];ow=(1,2) if sd==0 else (3,4)
 for i in range(32):
  v=B[i]
  if v in ow:
   for t in ST[i]:
    if not B[t] and FW(v,i,t):o.append(((i,t),()))
 return o
def mk(mv):
 global SC,MT,NP
 pa,ta=mv;a,b=pa[0],pa[-1];v=B[a]
 sv=(v,[(t,B[t]) for t in ta],a,b,SC,MT,NP)
 nv=v+1 if CR(v,b) else v
 SC+=CT[nv][b]-CT[v][a];MT+=MV[nv]-MV[v]
 for t,tv in sv[1]:SC-=CT[tv][t];MT-=MV[tv];B[t]=0
 NP-=len(ta);B[a]=0;B[b]=nv
 return sv
def un(sv):
 global SC,MT,NP
 v,tk,a,b,SC,MT,NP=sv;B[b]=0;B[a]=v
 for t,tv in tk:B[t]=tv
class TO(Exception):pass
ND=[0];CP=[0];TT={};HS=[0]*1024;BM=[None]
def qs(sd,al,be,pl,nc,tp):
 ND[0]+=1
 if ND[0]>CP[0]:raise TO
 if nc>=40:return MT//8*(2*sd-1)
 c=gc(sd)
 if not c:
  q=gq(sd)
  if not q:return -100000+pl
 if tp>=400:return 0
 if not c:
  s=SC+MT*max(0,20-NP)//10+(len(q)-len(gq(1-sd)))*(3-6*sd)
  return s if sd==0 else -s
 bs=-I
 for m in c:
  u=mk(m);v=-qs(1-sd,-be,-al,pl+1,0,tp+1);un(u)
  if v>bs:bs=v
  if v>al:al=v
  if al>=be:break
 return bs
def mo(m,tt):
 if m==tt:return 10**7
 pa,ta=m
 if ta:return 10**6+sum(abs(MV[B[t]]) for t in ta)*16-abs(MV[B[pa[0]]])
 return HS[pa[0]*32+pa[-1]]
def sr(sd,dp,al,be,pl,nc,tp):
 if dp<=0:return qs(sd,al,be,pl,nc,tp)
 ND[0]+=1
 if ND[0]>CP[0]:raise TO
 if nc>=40:return MT//8*(2*sd-1)
 ky=(bytes(B),sd,nc if nc>15 else 0)
 en=TT.get(ky);tt=None
 if en:
  ed,evv,ef,em=en;tt=em
  if ed>=dp:
   if ef==0:return evv
   if ef==1:al=max(al,evv)
   else:be=min(be,evv)
   if al>=be:return evv
 ms=gc(sd) or gq(sd)
 if not ms:return -100000+pl
 if tp>=400:return 0
 ms.sort(key=lambda m:-mo(m,tt))
 bs=-I;bm=None;a=al
 for m in ms:
  u=mk(m);v=-sr(1-sd,dp-1,-be,-a,pl+1,0 if m[1] else nc+1,tp+1);un(u)
  if v>bs:bs=v;bm=m
  if v>a:
   a=v
   if a>=be:
    if not m[1]:HS[m[0][0]*32+m[0][-1]]+=dp*dp
    break
 TT[ky]=(dp,bs,0 if al<bs<be else 1 if bs>=be else 2,bm)
 if pl==0:BM[0]=bm
 return bs
def rt(sd,nc,tp):
 TT.clear();ND[0]=0;CP[0]=8600+(24-NP)*860
 bs=None
 for d in range(1,48):
  BM[0]=None
  try:sr(sd,d,-I,I,0,nc,tp)
  except TO:break
  if BM[0] is None:break
  bs=BM[0]
 return bs
U2=os.environ["MAKEFUN_ENV_URL"]
def po(p,b):
 for _ in range(4):
  try:
   q=R.Request(U2+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
   with R.urlopen(q) as r:return json.loads(r.read())
  except Exception:
   if p=="/move":return po("/game",{})
 raise SystemExit
def ps(pos):
 global B,SC,MT,NP
 f=pos.split();B=[0]*32;SC=MT=NP=0
 for i,ch in enumerate(f[0]):
  v=".bBwW".index(ch);B[i]=v
  if v:SC+=CT[v][i];MT+=MV[v];NP+=1
 return (f[1]=="w"),int(f[2])
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  sd,nc=ps(g["position"]);ms=gc(sd) or gq(sd)
  m=ms[0] if len(ms)==1 else rt(sd,nc,g["plies"]) if ms else None
  s="".join("abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1) for i in m[0]) if m else g["legal_moves"][0]
  if s not in g["legal_moves"]:s=g["legal_moves"][0]
  g=po("/move",{"game":g["game"],"move":s})
