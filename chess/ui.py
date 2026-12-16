# ui.py - shared graphics, piece sprites and menus for chess.py
try:
  import orbit
except ImportError:
  orbit=None
from casioplot import set_pixel as sp,show_screen as ss,draw_string as ds,getkey as gk
LEFT,RIGHT,DOWN,UP,OK,EXE,K0,K1,K2=23,25,34,14,24,95,91,81,82
BG=(12,12,18);PN=(22,24,36);BR=(50,56,84);FR=(74,84,128);TX=(230,232,242);DM=(122,130,156)
GD=(255,190,40);AC=(0,190,255);RE=(240,70,80);SA=(18,40,58)
LT=(28,28,36);DK=(142,62,70);SL=(206,150,30);CK=(214,46,56);LTL=(66,58,30);DKL=(176,106,58)
WF=(246,240,234);WO=(84,38,38);BF=(8,8,12);BO=(196,198,212)
C=22
TC=[[1,0],[2,1],[3,0],[3,2],[5,0],[5,3],[10,0],[10,5],[15,10],[30,0],[30,20],[0,0]]
cf=[0,11]   # elo range (0=100-800, 1=801-1600), time preset (11 = No limit)
lv=4;pl=1
PB=((0x30,0x78,0x78,0x30,0x30,0x78,0x78,0xFC,0x1FE,0x1FE),
(0x60,0xF8,0x1FC,0x3FC,0x3BC,0xFE,0x7C,0xFC,0x1FE,0x1FE),
(0x30,0x78,0xFC,0xEC,0xFC,0x78,0x30,0xFC,0x1FE,0x1FE),
(0x37B,0x1FE,0xFC,0xFC,0xFC,0xFC,0xFC,0x1FE,0x3FF,0x3FF),
(0x2B5,0x1FE,0xFC,0x78,0x78,0x78,0xFC,0x1FE,0x3FF,0x3FF),
(0x30,0xFC,0x30,0x78,0xFC,0x78,0x78,0x1FE,0x3FF,0x3FF))
def rect(x,y,w,h,c):
  for j in range(y,y+h):
    for i in range(x,x+w):sp(i,j,c)
def dot(x,y,r,c):
  for j in range(-r,r+1):
    for i in range(-r,r+1):
      if i*i+j*j<=r*r:sp(x+i,y+j,c)
def frm(x,y,w,h,c,t=2):
  rect(x,y,w,t,c);rect(x,y+h-t,w,t,c);rect(x,y,t,h,c);rect(x+w-t,y,t,h,c)
def box(x,y,w,h,f,b):
  rect(x,y,w,h,b);rect(x+2,y+2,w-4,h-4,f)
def pic(x,y,v):
  bm=PB[abs(v)-1]
  if v>0:f=WF;o=WO
  else:f=BF;o=BO
  for r in range(10):
    w=bm[r]
    if w:
      u=bm[r-1] if r else 0;d=bm[r+1] if r<9 else 0
      for c in range(10):
        s=9-c
        if (w>>s)&1:
          a=x+c*2;b=y+r*2
          sp(a,b,f);sp(a+1,b,f);sp(a,b+1,f);sp(a+1,b+1,f)
          if not (w>>(s+1))&1:sp(a-1,b,o);sp(a-1,b+1,o)
          if not (w*2>>s)&1:sp(a+2,b,o);sp(a+2,b+1,o)
          if not (u>>s)&1:sp(a,b-1,o);sp(a+1,b-1,o)
          if not (d>>s)&1:sp(a,b+2,o);sp(a+1,b+2,o)
def wk():
  k=0
  while not k:k=gk()
  while gk()==k:pass
  return k
def tname():
  m,i=TC[cf[1]]
  if not m:return "No limit"
  e=m*60+i*40
  return str(m)+"+"+str(i)+" "+("Bullet" if e<180 else "Blitz" if e<480 else "Rapid" if e<1500 else "Classical")
def save():
  try:
    f=open("chess.cfg","w");f.write(",".join([str(x) for x in cf+[v for t in TC for v in t]]));f.close()
  except:pass
def load():
  try:
    f=open("chess.cfg");p=[int(x) for x in f.read().split(",")];f.close()
    for j in range(len(TC)):TC[j]=[p[2+j*2],p[3+j*2]]
    cf[0]=p[0]%2;cf[1]=p[1]%len(TC)
  except:pass
def row(y,t,a):
  box(30,y,324,26,SA if a else PN,AC if a else BR);ds(44,y+6,t,TX if a else DM,"medium")
def head(t):
  rect(0,0,384,192,BG);ds(192-len(t)*8,6,t,AC,"large");rect(90,32,204,2,BR)
def menu():
  rect(0,0,384,192,BG);ds(126,6,"CHESS",AC,"large");rect(120,32,144,2,BR)
  for i in range(6):
    x=120+i*24;rect(x,40,24,24,DK if i%2==0 else LT);pic(x+2,42,(6,5,4,3,2,1)[i]*(1 if i%2==0 else -1))
  ds(100,172,"Made by "+orbit.dec("Ykylrc bc Apgqrm"),DM,"small");ds(96,152,"UP/DOWN move     OK select",DM,"small")
  s=0
  while 1:
    for i in range(2):
      y=76+i*34;a=i==s;box(110,y,164,28,SA if a else PN,AC if a else BR)
      t=("PLAY","SETTINGS")[i];ds(192-len(t)*5,y+7,t,TX if a else DM,"medium")
    ss();k=wk()
    if k==UP or k==DOWN:s=1-s
    elif k==OK or k==EXE:return s
def sets():
  head("SETTINGS");s=0
  while 1:
    m,i=TC[cf[1]]
    rows=("Elo range  < "+("100-800","801-1600")[cf[0]]+" >","Time  < "+tname()+" >","Minutes  < "+(str(m) if m else "-")+" >","Add secs  < "+(str(i) if m else "-")+" >")
    for j in range(4):row(44+j*30,rows[j],j==s)
    ds(44,166,"UP/DOWN row    LEFT/RIGHT change",DM,"small");ds(44,178,"EXE = save and back",DM,"small")
    ss();k=wk()
    if k==UP:s=(s-1)%4
    elif k==DOWN:s=(s+1)%4
    elif k==EXE:
      save();return
    elif k==LEFT or k==RIGHT:
      d=1 if k==RIGHT else -1
      if s==0:cf[0]=1-cf[0]
      elif s==1:cf[1]=(cf[1]+d)%len(TC)
      elif m and s==2:TC[cf[1]][0]=max(1,min(60,m+d))
      elif m and s==3:TC[cf[1]][1]=max(0,min(30,i+d))
def setup():
  global lv,pl
  head("NEW GAME");s=0
  while 1:
    for i in range(2):row(50+i*34,("Player vs Player","Player vs Bot")[i],i==s)
    ds(60,140,"Time: "+tname()+"  (see Settings)",DM,"small");ds(60,160,"UP/DOWN move   OK select   EXE back",DM,"small")
    ss();k=wk()
    if k==UP or k==DOWN:s=1-s
    elif k==EXE:return 0
    elif k==OK:break
  if not s:return (0,1,0,None)
  rect(0,36,384,156,BG);r=0
  while 1:
    elo=cf[0]*800+100*(lv+1)
    rows=("Level  < "+str(elo)+" >","Play as  < "+("White","Black","Random")[(1,-1,0).index(pl)]+" >","START")
    for j in range(3):row(44+j*30,rows[j],j==r)
    ds(44,142,"Elo range: "+("100-800","801-1600")[cf[0]],DM,"small");ds(44,154,"Time: "+tname(),DM,"small");ds(44,170,"LEFT/RIGHT change   OK start   EXE back",DM,"small")
    ss();k=wk()
    if k==UP:r=(r-1)%3
    elif k==DOWN:r=(r+1)%3
    elif k==EXE:return 0
    elif k==LEFT or k==RIGHT:
      d=1 if k==RIGHT else -1
      if r==0:lv=(lv+d)%8
      elif r==1:pl=(1,-1,0)[((1,-1,0).index(pl)+d)%3]
    elif k==OK:break
  return (1,pl,elo,__import__("bot2" if cf[0] else "bot1"))
