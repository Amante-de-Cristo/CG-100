# rules.py - chess rules, moves and evaluation (part of the chess project)
N8=((-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1))
KD=((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1))
BD=((-1,-1),(-1,1),(1,-1),(1,1))
RD=((-1,0),(1,0),(0,-1),(0,1))
QD=BD+RD
ST=[-4,-2,-3,-5,-6,-3,-2,-4]+[-1]*8+[0]*32+[1]*8+[4,2,3,5,6,3,2,4]
VAL=(0,100,320,330,500,900,0)
CB=[min(i>>3,7-(i>>3),i&7,7-(i&7)) for i in range(64)]
def att(b,sq,by):
  r=sq>>3;f=sq&7;pr=r+by
  if pr>=0 and pr<8:
    if f>0 and b[pr*8+f-1]==by:return 1
    if f<7 and b[pr*8+f+1]==by:return 1
  for d in N8:
    rr=r+d[0];ff=f+d[1]
    if rr>=0 and rr<8 and ff>=0 and ff<8 and b[rr*8+ff]==2*by:return 1
  for d in KD:
    rr=r+d[0];ff=f+d[1]
    if rr>=0 and rr<8 and ff>=0 and ff<8 and b[rr*8+ff]==6*by:return 1
  for ds,q in ((BD,3),(RD,4)):
    for d in ds:
      rr=r+d[0];ff=f+d[1]
      while rr>=0 and rr<8 and ff>=0 and ff<8:
        v=b[rr*8+ff]*by
        if v:
          if v==q or v==5:return 1
          break
        rr+=d[0];ff+=d[1]
  return 0
def ev(b):
  s=0
  for i in range(64):
    v=b[i]
    if v:
      a=v if v>0 else -v;x=VAL[a]
      if a<4:x+=CB[i]*5
      if a==1:x+=((7-(i>>3)) if v>0 else (i>>3))*4
      s+=x if v>0 else -x
  return s
def cant(b,sd):
  n=0
  for v in b:
    v*=sd
    if v>0 and v!=6:
      if v==1 or v>3:return 0
      n+=1
  return n<2
class Pos:
  def __init__(s):
    s.b=ST[:];s.side=1;s.cs=[1,1,1,1];s.ep=-1;s.hm=0;s.st=[]
  def pm(s):
    b=s.b;sd=s.side;L=[];add=L.append
    for i in range(64):
      v=b[i]*sd
      if v<=0:continue
      r=i>>3;f=i&7
      if v==1:
        d=-sd;pr=0 if sd>0 else 7;t=i+8*d
        if b[t]==0:
          if (t>>3)==pr:
            for q in (5,4,3,2):add((i,t,q))
          else:
            add((i,t,0))
            if r==(6 if sd>0 else 1) and b[t+8*d]==0:add((i,t+8*d,0))
        for g in (-1,1):
          if f+g<0 or f+g>7:continue
          u=t+g
          if b[u]*sd<0 or (u==s.ep and b[u]==0):
            if (u>>3)==pr:
              for q in (5,4,3,2):add((i,u,q))
            else:add((i,u,0))
      elif v==2 or v==6:
        for d in (N8 if v==2 else KD):
          rr=r+d[0];ff=f+d[1]
          if rr>=0 and rr<8 and ff>=0 and ff<8 and b[rr*8+ff]*sd<=0:add((i,rr*8+ff,0))
        o=60 if sd>0 else 4;k=0 if sd>0 else 2
        if v==6 and i==o and not att(b,o,-sd):
          if s.cs[k] and b[o+1]==0 and b[o+2]==0 and b[o+3]==4*sd and not att(b,o+1,-sd):add((o,o+2,0))
          if s.cs[k+1] and b[o-1]==0 and b[o-2]==0 and b[o-3]==0 and b[o-4]==4*sd and not att(b,o-1,-sd):add((o,o-2,0))
      else:
        for d in (BD if v==3 else RD if v==4 else QD):
          rr=r+d[0];ff=f+d[1]
          while rr>=0 and rr<8 and ff>=0 and ff<8:
            t=rr*8+ff;w=b[t]*sd
            if w>0:break
            add((i,t,0))
            if w<0:break
            rr+=d[0];ff+=d[1]
    return L
  def make(s,m):
    f,t,p=m;b=s.b;v=b[f];c=b[t];sd=s.side;a=v*sd
    s.st.append((m,c,s.cs[:],s.ep,s.hm))
    b[t]=v;b[f]=0
    if a==1:
      if t==s.ep and c==0 and (f&7)!=(t&7):b[t+8*sd]=0
      if p:b[t]=p*sd
    elif a==6:
      if t-f==2:b[f+1]=b[f+3];b[f+3]=0
      elif f-t==2:b[f-1]=b[f-4];b[f-4]=0
    cs=s.cs
    if a==6:
      if sd>0:cs[0]=0;cs[1]=0
      else:cs[2]=0;cs[3]=0
    for q in (f,t):
      if q==63:cs[0]=0
      elif q==56:cs[1]=0
      elif q==7:cs[2]=0
      elif q==0:cs[3]=0
    s.ep=(f+t)//2 if a==1 and abs(t-f)==16 else -1
    s.hm=0 if a==1 or c else s.hm+1
    s.side=-sd
  def unmake(s):
    m,c,cs,ep,hm=s.st.pop();f,t,p=m;b=s.b;sd=-s.side;s.side=sd;v=b[t]
    if p:v=sd
    b[f]=v;b[t]=c;a=v*sd
    if a==1 and t==ep and c==0 and (f&7)!=(t&7):b[t+8*sd]=-sd
    elif a==6:
      if t-f==2:b[f+3]=b[f+1];b[f+1]=0
      elif f-t==2:b[f-4]=b[f-1];b[f-1]=0
    s.cs=cs;s.ep=ep;s.hm=hm
  def chk(s):
    return att(s.b,s.b.index(6*s.side),-s.side)
  def legal(s):
    L=[];sd=s.side
    for m in s.pm():
      s.make(m)
      if not att(s.b,s.b.index(6*sd),-sd):L.append(m)
      s.unmake()
    return L
  def mate1(s,m):
    s.make(m);r=0
    if s.chk() and not s.legal():r=1
    s.unmake()
    return r
