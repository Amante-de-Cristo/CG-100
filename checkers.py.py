from casioplot import *
try:
  from random import randint
except ImportError:
  def randint(a,b):
    return a
sp=set_pixel
S=24
BG=(14,18,28);DK=(46,58,82);SL=(92,122,168);GD=(255,176,0)
WH=(255,255,255);TX=(225,230,240);GY=(125,136,156)
BL=(64,148,255);PK=(255,100,175);GN=(40,200,100);RD=(240,60,70)
R=[int((81-j*j)**0.5) for j in range(-9,10)]
V=[0,100,100,170,170]
DEP=3
SPD=20000
col=[GY,0,0];nm=["","",""]
B=[0]*64;sel=-1;tt=[];tg=[];cur=[5,0];md=1;hn="";lv=1
def fl(x,y,w,h,k):
  for j in range(y,y+h):
    for i in range(x,x+w):sp(i,j,k)
def dot(x,y,r,k):
  for j in range(-r,r+1):
    for i in range(-r,r+1):
      if i*i+j*j<=r*r:sp(x+i,y+j,k)
def pc(x,y,v):
  k=col[2-(v&1)]
  for j in range(-9,10):
    w=R[j+9]
    for i in range(x-w,x+w+1):sp(i,y+j,k)
  if v>2:dot(x,y,3,WH)
def bd(r,c,k):
  x=c*S;y=r*S
  for i in range(S):
    for t in (0,1):
      sp(x+i,y+t,k);sp(x+i,y+S-1-t,k);sp(x+t,y+i,k);sp(x+S-1-t,y+i,k)
def bc(r,c):
  return BG if (r+c)%2==0 else (SL if r*8+c==sel else DK)
def cell(r,c):
  i=r*8+c;x=c*S;y=r*S;cu=cur[0]==r and cur[1]==c
  if (r+c)&1:
    fl(x,y,S,S,SL if i==sel else DK)
    v=B[i]
    if v:pc(x+12,y+12,v)
    elif i in tt:dot(x+12,y+12,4,GD)
    if cu:bd(r,c,GD)
  else:bd(r,c,GD if cu else BG)
def go(r,c):
  bd(cur[0],cur[1],bc(cur[0],cur[1]))
  cur[0]=r;cur[1]=c
  bd(r,c,GD)
def pick(i,mv):
  global sel,tg,tt
  o=[sel]+tt
  sel=i
  tg=mv[i] if i>=0 else []
  tt=[m[0] for m in tg]
  for x in o+[i]+tt:
    if x>=0:cell(x>>3,x&7)
def hint(s):
  global hn
  if s!=hn:
    fl(200,80,184,14,BG)
    if s:draw_string(200,80,s,GY,"small")
    hn=s
def pan(t,s):
  fl(214,40,170,24,BG)
  dot(206,52,7,col[t])
  draw_string(222,42,s,TX)
  fl(222,100,44,50,BG)
  for u in (1,2):
    dot(206,112+u*24-24,6,col[u])
    draw_string(222,104+u*24-24,str(B.count(u)+B.count(u+2)),TX)
def gen(b,pl,f):
  sm={};jm={}
  for i in range(64):
    v=b[i]
    if v==0 or 2-(v&1)!=pl or (f>=0 and i!=f):continue
    r=i>>3;c=i&7
    for dr in (-1,1):
      if v<3 and dr!=(1 if pl==2 else -1):continue
      for dc in (-1,1):
        r1=r+dr;c1=c+dc
        if r1<0 or r1>7 or c1<0 or c1>7:continue
        j=r1*8+c1
        if b[j]==0:sm[i]=sm.get(i,[])+[(j,-1)]
        elif 2-(b[j]&1)!=pl:
          r2=r1+dr;c2=c1+dc
          if r2>=0 and r2<8 and c2>=0 and c2<8 and b[r2*8+c2]==0:jm[i]=jm.get(i,[])+[(r2*8+c2,j)]
  if jm:return jm
  if f>=0:return {}
  return sm
def step(b,i,j,k):
  v=b[i];b[i]=0;b[j]=v
  if k>=0:b[k]=0
  if v<3 and (j>>3)==(0 if v==1 else 7):
    b[j]=v+2
    return 1
  return 0
def ev(b,pl):
  s=0
  for i in range(64):
    v=b[i]
    if v:
      o=2-(v&1)
      x=V[v]
      if v<3:
        if o==1:x+=(7-(i>>3))*2
        else:x+=(i>>3)*2
      s+=x if o==pl else -x
  return s
def srch(b,pl,f,d,a,z):
  mv=gen(b,pl,f)
  if not mv:return -9000-d
  if d<1:return ev(b,pl)
  best=-99999
  for i in mv:
    for j,k in mv[i]:
      n=b[:]
      pr=step(n,i,j,k)
      if k>=0 and not pr and gen(n,pl,j):s=srch(n,pl,j,d-1,a,z)
      else:s=-srch(n,3-pl,-1,d-1,-z,-a)
      if s>best:best=s
      if best>a:a=best
      if a>=z:return best
  return best
def bot(f):
  d=DEP;nz=3
  if lv==0:
    d=1;nz=40
  m=nz+1
  mv=gen(B,2,f);bs=-99999;bm=None
  for i in mv:
    for j,k in mv[i]:
      n=B[:]
      pr=step(n,i,j,k)
      if k>=0 and not pr and gen(n,2,j):s=srch(n,2,j,d-1,bs-m,99999)
      else:s=-srch(n,1,-1,d-1,-99999,-(bs-m))
      s+=randint(0,nz)
      if s>bs:
        bs=s;bm=(i,j,k)
  return bm
def ask(mv,f):
  show_screen()
  while 1:
    k=getkey()
    r=cur[0];c=cur[1]
    if k==14:r=max(0,r-1)
    elif k==34:r=min(7,r+1)
    elif k==23:c=max(0,c-1)
    elif k==25:c=min(7,c+1)
    elif k==91:return None
    elif k==24 or k==95:
      i=r*8+c
      for m in tg:
        if m[0]==i:return (sel,i,m[1])
      if f<0:
        if i==sel:pick(-1,mv)
        elif i in mv:pick(i,mv)
    if r!=cur[0] or c!=cur[1]:go(r,c)
    if k:
      show_screen()
      for i in range(SPD):pass
def bg():
  clear_screen()
  for y in range(192):
    for x in range(384):sp(x,y,BG)
    if y%48==47:show_screen()
def mst(e):
  draw_string(100,8,"CHECKERS",BG if e else TX,"large")
  draw_string(48,70,"You GREEN, Bot RED",BG if e else GY,"small")
  draw_string(48,142,"BLUE vs PINK",BG if e else GY,"small")
  draw_string(24,160,"Up/Down: mode  Left/Right: level",BG if e else GY,"small")
  draw_string(10,178,"Made by Amante de Cristo, using Claude.ai",BG if e else (84,96,120),"small")
def mrow(s,e):
  for n in (0,1):
    a=n==s
    fl(24,48+n*72,20,22,BG)
    if a and not e:draw_string(24,48+n*72,">",BL)
    draw_string(48,48+n*72,("1 PLAYER vs BOT","2 PLAYERS (PvP)")[n],BG if e else (BL if a else GY))
def mlv(s,c,e):
  if c:fl(48,88,300,22,BG)
  draw_string(48,88,"Level: < "+("EASY","HARD")[lv]+" >",BG if e else (BL if s==0 else GY))
def menu():
  global lv
  bg()
  s=0
  mst(0);mrow(s,0);mlv(s,0,0);show_screen()
  while 1:
    k=getkey()
    if k==14 or k==34:s=1-s
    elif (k==23 or k==25) and s==0:lv=1-lv
    elif k==24 or k==95:
      mst(1);mrow(s,1);mlv(s,0,1)
      return s+1
    if k:
      mrow(s,0);mlv(s,k==23 or k==25,0);show_screen()
      for i in range(SPD):pass
def play():
  global sel,tt,tg,hn
  for i in range(64):
    r=i>>3
    B[i]=0
    if (r+i)&1:
      if r<3:B[i]=2
      elif r>4:B[i]=1
  if md==1:
    col[1]=GN;col[2]=RD;nm[1]="YOU";nm[2]="BOT"
  else:
    col[1]=BL;col[2]=PK;nm[1]="BLUE";nm[2]="PINK"
  sel=-1;tt=[];tg=[];hn="";cur[0]=5;cur[1]=0
  for i in range(64):
    if (((i>>3)+i)&1):cell(i>>3,i&7)
    if (i&7)==7:show_screen()
  fl(192,0,2,192,DK)
  draw_string(200,4,"CHECKERS",TX)
  e="2 PLAYERS"
  if md==1:e="1 PLAYER: "+("EASY","HARD")[lv]
  draw_string(200,24,e,GY,"small")
  draw_string(270,104,nm[1],TX);draw_string(270,128,nm[2],TX)
  for n in range(3):
    draw_string(200,150+n*12,("Arrows: move cursor","OK: pick / move","0: back to menu")[n],GY,"small")
  t=1;f=-1;q=0
  while 1:
    mv=gen(B,t,f)
    if not mv or q>=80:break
    cp=mv[list(mv)[0]][0][1]>=0
    pan(t,"YOUR TURN" if md==1 and t==1 else nm[t]+" TURN")
    if md==1 and t==2:
      hint("Thinking...");show_screen()
      m=bot(f)
    else:
      hint("Keep jumping!" if f>=0 else ("Capture required!" if cp else ""))
      if f>=0:
        go(f>>3,f&7);pick(f,mv)
      m=ask(mv,f)
      if not m:return
    i,j,k=m
    mn=B[i]<3
    pr=step(B,i,j,k)
    pick(-1,mv)
    go(j>>3,j&7)
    for x in (i,j,k):
      if x>=0:cell(x>>3,x&7)
    q=0 if k>=0 or mn else q+1
    if k>=0 and not pr and gen(B,t,j):f=j
    else:
      f=-1;t=3-t
  w=0 if q>=80 else 3-t
  e=nm[w]+" WINS"
  if md==1:e="YOU WIN!" if w==1 else "BOT WINS"
  if w==0:e="DRAW"
  pan(w,e)
  hint("OK = back to menu")
  show_screen()
  while getkey() not in (24,95):pass
while 1:
  md=menu()
  play()
