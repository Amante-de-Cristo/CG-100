# slither.py - Slither.io style game for Casio fx-CG100
# Needs orbit.py in the same folder, or the game will not start.
try:
  import orbit
except ImportError:
  orbit=None
from casioplot import set_pixel as sp,show_screen as ss,draw_string as ds,getkey as gk
from random import randint as ri,random as rf
from math import sin,cos,atan2
BG=(6,8,18);GD=(44,50,88);TX=(225,230,240);DM=(110,120,150)
AC=(0,210,255);EY=(255,255,255);PU=(10,10,20);RD=(255,60,80);PN=(18,22,42);YL=(255,220,60)
SK=(((0,255,140),(0,150,90)),((255,80,150),(150,40,90)),
((255,180,0),(170,100,0)),((170,110,255),(100,60,180)),
((0,190,255),(0,100,170)),((255,255,255),(255,60,60)))
FC=((255,80,80),(255,230,60),(80,255,160),(110,170,255),(255,120,230),(255,150,60))
FD=((90,28,28),(90,80,20),(28,90,56),(38,60,90),(90,42,80),(90,52,20))
NM=("YOU","VIPER","NOVA")
R=400;C=400;CG=67;SP=4
LV=(("EASY",2.8,16,1,2,0,0.14),("MEDIUM",3.5,24,0,5,0,0.19),("HARD",3.8,32,0,10,1,0.22))
G=[0]*4489;FG=[0]*4489
BX=[int(C+R*cos(i*0.008727)) for i in range(720)]
BY=[int(C+R*sin(i*0.008727)) for i in range(720)]
F=[];VF=[];D=[];Q=[];MP=[];LB=[]
P=None;S=[];OS=[];best=0;skin=0;ko=0;msg="";mt=0
def rect(x,y,w,h,c):
  for j in range(y,y+h):
    for i in range(x,x+w):sp(i,j,c)
def wr(k):
  while gk()==k:pass
OF={}
for w in (3,5,6,7):OF[w]=[(i,j) for j in range(w) for i in range(w) if i%(w-1) or j%(w-1)]
def wd(m):
  return 3+(1 if m>59 else 0)
def dr(x,y,w,c,sp=sp):
  if w==1:sp(x,y,c)
  elif w==2:sp(x,y,c);sp(x+1,y,c);sp(x,y+1,c);sp(x+1,y+1,c)
  elif w==4:
    for j in (y+1,y+2):sp(x,j,c);sp(x+1,j,c);sp(x+2,j,c);sp(x+3,j,c)
    sp(x+1,y,c);sp(x+2,y,c);sp(x+1,y+3,c);sp(x+2,y+3,c)
  elif w in OF:
    for o in OF[w]:sp(x+o[0],y+o[1],c)
  else:
    for j in range(y,y+w):
      for i in range(x,x+w):sp(i,j,c)
def put(x,y,w,c):
  if x<0 or y<0 or x+w>384 or y+w>192:return
  if y<66 and x+w>296:return
  if y+w>138 and x+w>330:return
  if y+w>174 and x<116:return
  D.append((y<<12)|(x<<3)|w);dr(x,y,w,c)
def cell(x,y):
  return (int(y)//12)*CG+int(x)//12
def out(x,y,m):
  dx=x-C;dy=y-C
  return dx*dx+dy*dy>(R-m)*(R-m)
def rp(m):
  while 1:
    x=ri(m,799-m);y=ri(m,799-m)
    if not out(x,y,m):return x,y
def far():
  while 1:
    x,y=rp(40)
    if P is None or abs(x-P.x)+abs(y-P.y)>220:return x,y
def fmark(x,y,v):
  cx=int(x)//12;cy=int(y)//12
  for yy in (cy-1,cy,cy+1):
    if yy>=0 and yy<CG:
      for xx in (cx-1,cx,cx+1):
        if xx>=0 and xx<CG:FG[yy*CG+xx]+=v
def addf(x,y,ci,v):
  if len(F)<280 and not out(x,y,4):
    F.append([int(x),int(y),ci,v,1]);fmark(x,y,1)
class Sn:
  def __init__(s,i,sk,v,tr):
    s.i=i;s.c=SK[sk][0];s.c2=SK[sk][1];s.v0=v;s.tr=tr
    s.a=0;s.rt=0;s.b=[];s.m=0
  def spawn(s,x,y,a):
    s.x=float(x);s.y=float(y);s.ang=a;s.ta=a;s.a=1;s.m=10;s.b=[(x,y)]
    s.d=0;s.bt=0;s.t=0;s.tx=x;s.ty=y;s.v=s.v0
def eat(s,x,y):
  r=8+s.m//50
  for f in F:
    if abs(f[0]-x)<r and abs(f[1]-y)<r:
      F.remove(f);f[4]=0;fmark(f[0],f[1],-1);s.m+=f[3]
      if s is P:
        for k in range(3):Q.append([f[0],f[1],rf()*3-1.5,rf()*3-1.5,5,FC[f[2]]])
      return
def kill(s,o):
  global ko,msg,mt
  s.a=0;s.rt=40
  if o==1:ko+=1;msg="You ate "+NM[s.i-1]+"!";mt=45
  for p in s.b:
    c=cell(p[0],p[1])
    if G[c]==s.i:G[c]=0
    addf(p[0]+ri(-3,3),p[1]+ri(-3,3),ri(0,5),2)
  for k in range(8):Q.append([s.x,s.y,rf()*5-2.5,rf()*5-2.5,8,s.c])
  s.b=[]
def move(s):
  d=(s.ta-s.ang+3.1416)%6.2832-3.1416;t=s.tr*(1-min(0.4,s.m/600))
  d=max(-t,min(t,d))
  s.ang+=d;ca=cos(s.ang);sa=sin(s.ang)
  s.x+=ca*s.v;s.y+=sa*s.v;x=s.x;y=s.y
  if out(x,y,0):kill(s,0);return
  c=cell(x,y);o=G[c]
  if o and o!=s.i:kill(s,o);return
  if FG[c]:eat(s,x,y)
  s.d+=s.v;b=s.b;w=wd(s.m)
  while s.d>=w:
    s.d-=w;px=x-ca*s.d;py=y-sa*s.d
    b.insert(0,(int(px),int(py)));G[cell(px,py)]=s.i
  n=(24+s.m//3*4)//w
  while len(b)>n:
    t=b.pop();tc=cell(t[0],t[1])
    if G[tc]==s.i and cell(b[-1][0],b[-1][1])!=tc:G[tc]=0
def safe(s,a,lv):
  ca=cos(a);sa=sin(a)
  for k in (lv[2]//2,lv[2]):
    nx=s.x+ca*k;ny=s.y+sa*k
    if out(nx,ny,4):return 0
    if not lv[3]:
      o=G[cell(nx,ny)]
      if o and o!=s.i:return 0
  return 1
def ai(s,lv):
  x=s.x;y=s.y;s.t-=1;s.v=s.v0
  if s.t<=0 or abs(s.tx-x)+abs(s.ty-y)<10:
    s.t=10+ri(0,10);bd=9999;s.tx,s.ty=rp(40)
    for _ in range(lv[4]):
      if F:
        f=F[ri(0,len(F)-1)];dd=abs(f[0]-x)+abs(f[1]-y)
        if dd<bd and dd<220:bd=dd;s.tx=f[0];s.ty=f[1]
  tx=s.tx;ty=s.ty
  if lv[5] and P.a and abs(P.x-x)+abs(P.y-y)<130:
    tx=P.x+cos(P.ang)*35;ty=P.y+sin(P.ang)*35;s.v=s.v0*1.5
  ta=atan2(ty-y,tx-x)
  for o in (0,0.4,-0.4,0.8,-0.8,1.3,-1.3,2,-2,2.8):
    a=ta+o
    if safe(s,a,lv):break
  s.ta=a
def render(fr):
  global D,MP,VF
  for e in D:dr((e>>3)&511,e>>12,e&7,BG)
  D=[];pt=put
  cx=int(P.x)-192;cy=int(P.y)-96
  dx=P.x-C;dy=P.y-C;nw=dx*dx+dy*dy>(R-230)*(R-230)
  for yy in range(-(cy%48),192,48):
    for xx in range(-(cx%48),384,48):
      if not nw or not out(xx+cx,yy+cy,0):pt(xx,yy,1,GD)
  if nw:
    i0=int(atan2(dy,dx)*114.59)
    for k in range(i0-60,i0+61,2):
      j=k%720;pt(BX[j]-cx,BY[j]-cy,2,RD)
  if fr&3==0:
    VF=[]
    for f in F:
      if abs(f[0]-P.x)<250 and abs(f[1]-P.y)<150:VF.append(f)
  for f in VF:
    x=f[0]-cx;y=f[1]-cy
    if f[4] and x>-2 and x<384 and y>-2 and y<192:
      z=f[3]+1
      if z>2:
        g=FD[f[2]];pt(x-1,y,1,g);pt(x+z,y,1,g);pt(x,y-1,1,g);pt(x,y+z,1,g)
      pt(x,y,z,FC[f[2]])
  for s in OS:
    if not s.a:continue
    w=wd(s.m);h=w//2;b=s.b;c1=s.c;c2=s.c2
    if abs(s.x-P.x)>230+len(b)*w or abs(s.y-P.y)>130+len(b)*w:continue
    if s.bt and fr&1:c1=EY
    k=len(b)-1
    while k>=0:
      p=b[k];pt(p[0]-cx-h,p[1]-cy-h,w,c1 if (k>>1)&1 else c2);k-=1
    x=int(s.x)-cx;y=int(s.y)-cy;pt(x-(w+2)//2,y-(w+2)//2,w+2,s.c)
    ex=-sin(s.ang)*2.5;ey=cos(s.ang)*2.5;fx=cos(s.ang);fy=sin(s.ang)
    for e in (1,-1):
      pt(int(x+ex*e)-1,int(y+ey*e)-1,2,EY);pt(int(x+ex*e+fx),int(y+ey*e+fy),1,PU)
  i=len(Q)-1
  while i>=0:
    q=Q[i];q[0]+=q[2];q[1]+=q[3];q[4]-=1
    if q[4]<=0:Q.pop(i)
    else:pt(int(q[0])-cx,int(q[1])-cy,1,q[5])
    i-=1
  if fr%3==0:
    for e in MP:rect(e[0],e[1],2,2,BG)
    MP=[]
    for s in S:
      if s.a:
        x=355+int((s.x-C)*0.058);y=164+int((s.y-C)*0.058)
        rect(x,y,2,2,EY if s is P else s.c);MP.append((x,y))
def board():
  global LB
  for e in LB:ds(e[0],e[1],e[2],BG,"small")
  LB=[];r=[]
  for s in S:
    if s.a:
      j=0
      while j<len(r) and r[j].m>=s.m:j+=1
      r.insert(j,s)
  for k in range(len(r)):
    s=r[k];t=str(k+1)+" "+NM[s.i-1]+" "+str(s.m)
    LB.append((300,4+k*12,t));ds(300,4+k*12,t,AC if s is P else TX,"small")
  t="Length "+str(P.m);LB.append((4,177,t));ds(4,177,t,TX,"small")
def pause():
  wr(95);ds(160,90,"PAUSED",RD,"medium");ss()
  while gk()!=95:pass
  wr(95);ds(160,90,"PAUSED",BG,"medium")
def over():
  rect(92,58,200,76,PN);rect(92,58,200,1,AC);rect(92,133,200,1,AC)
  ds(140,64,"GAME OVER",RD,"medium")
  ds(110,90,"Length "+str(P.m)+"   KO "+str(ko),TX,"small")
  ds(110,104,"Best "+str(best),DM,"small")
  ds(110,118,"EXE retry   OK menu",AC,"small")
  ss();wr(14);wr(24);wr(95)
  while 1:
    k=gk()
    if k==95:wr(95);return 1
    if k==24:wr(24);return 0
def game(li):
  global P,S,OS,best,F,VF,ko,D,Q,MP,LB,msg,mt
  lv=LV[li];F=[];VF=[];ko=0;P=None;D=[];Q=[];MP=[];LB=[];mt=0
  for j in range(4489):G[j]=0;FG[j]=0
  rect(0,0,384,192,BG)
  for k in range(120):
    a=k*0.0524;sp(356+int(25*cos(a)),165+int(25*sin(a)),DM)
  P=Sn(1,skin,3.8,0.25);P.spawn(C,C,0.0);S=[P]
  for k in range(2):
    b=Sn(k+2,(skin+k+1)%6,lv[1],lv[6]);x,y=far()
    b.spawn(x,y,rf()*6.28);S.append(b)
  OS=S[1:]+[P]
  for k in range(170):x,y=rp(5);addf(x,y,ri(0,5),1)
  fr=0;pu=0;kl=0
  while 1:
    k=gk()
    if not k:k=kl
    up=k==14
    if k==23:P.ta=P.ang-1
    elif k==25:P.ta=P.ang+1
    else:P.ta=P.ang
    P.v=P.v0
    if P.bt:
      P.bt-=1;P.v=6.4
      if fr%3==0:
        P.m-=1;t=P.b[-1];addf(t[0],t[1],ri(0,5),1)
      if P.m<=10:P.bt=0
    if k==95:pause()
    for s in S:
      if s.a:
        if s is not P and (fr+s.i)%3==0:ai(s,lv)
        move(s)
      elif s is not P:
        s.rt-=1
        if s.rt<=0:x,y=far();s.spawn(x,y,rf()*6.28)
    if not P.a:break
    if gk()==14:up=1
    if len(F)<170:x,y=rp(5);addf(x,y,ri(0,5),1)
    render(fr)
    if mt:
      mt-=1;ds(140,24,msg,YL if mt else BG,"small")
    if fr%30==0:board()
    kl=gk()
    if kl==14:up=1
    if up and not pu and not P.bt and P.m>12:P.bt=24
    pu=up;ss();fr+=1
  if P.m>best:best=P.m
  return over()
def menu(sel):
  global skin
  rect(0,0,384,192,BG)
  ds(122,8,"SLITHER",AC,"large")
  ds(40,146,"L/R turn  UP burst  EXE pause  AC quit",DM,"small")
  ds(110,172,"Made by "+orbit.dec("Ykylrc bc Apgqrm"),DM,"small")
  if best:ds(280,40,"Best "+str(best),YL,"small")
  while 1:
    rect(104,44,170,14,BG);rect(110,66,150,14,BG);rect(146,84,110,54,BG)
    c=SK[skin]
    for i in range(30):rect(112+i*5,48+int(3*sin(i*0.5)),5,5,c[0] if (i//2)&1 else c[1])
    ds(120,68,"< skin "+str(skin+1)+"/6 >",DM,"small")
    for i in range(3):
      ds(150,86+i*16,("> " if i==sel else "  ")+LV[i][0],AC if i==sel else TX,"small")
    ss()
    while 1:
      k=gk()
      if k in (14,34,23,25,95,24):break
    wr(k)
    if k==14:sel=(sel-1)%3
    elif k==34:sel=(sel+1)%3
    elif k==23:skin=(skin-1)%6
    elif k==25:skin=(skin+1)%6
    else:return sel
if orbit is None:
  rect(0,80,384,30,BG)
  ds(70,88,"orbit.py missing - game locked",RD,"small");ss()
else:
  sel=1
  while 1:
    sel=menu(sel)
    while game(sel):pass
