# chess.py - Chess for Casio fx-CG100 (dark theme)
# Files needed in the same folder: chess.py ui.py rules.py bot1.py bot2.py orbit.py
from ui import *
import rules
try:
  from time import ticks_ms as tk
except:
  tk=None
try:
  from random import randint
except ImportError:
  def randint(a,b):return (now()//7)%(b-a+1)+a
LMS=30        # only used if the calculator has no time module: ms per loop
X0=14;Y0=4
P=None;BM=None;sel=-1;tg=[];lm=[];ck=-1;cur=52;fl=0;ls=[];res="";keys=[];tm=[0,0];hs=[]
tl=0;inc=0;fc=0;mode=0;me=1;ye=1;elo=1200
H=("Arrows move   OK pick/move","EXE cancel  1 pause  2 undo")
def cell(i):
  s=63-i if fl else i;x=X0+(s&7)*C;y=Y0+(s>>3)*C;dk=((i>>3)+(i&7))&1
  c=DK if dk else LT
  if i in lm:c=DKL if dk else LTL
  if i==sel:c=SL
  elif i==ck:c=CK
  rect(x,y,C,C,c);v=P.b[i]
  if v:pic(x+1,y+1,v)
  if i in tg:
    if v:frm(x,y,C,C,GD,2)
    else:dot(x+11,y+11,4,GD)
  if i==cur:frm(x,y,C,C,AC,2)
def now():
  global fc
  if tk:return tk()
  fc+=1
  return fc*LMS
def yy(i):
  return 96 if (i==1)==(fl==1) else 34
def clk(i):
  y=yy(i)+20;rect(208,y,120,16,PN)
  if tl:
    s=(tm[i]+999)//1000;ds(208,y,str(s//60)+":"+("0" if s%60<10 else "")+str(s%60),RE if tm[i]<20000 else TX,"medium")
  else:ds(208,y,"--:--",DM,"medium")
def ind():
  for i in (0,1):
    y=yy(i);a=(P.side>0)==(i==0);frm(198,y,180,40,AC if a else BR);rect(352,y+14,16,16,PN)
    if a:dot(360,y+22,4,GD)
def say(s,c):
  rect(198,80,182,12,BG)
  if s:ds(198,80,s,c,"small")
def stat():
  say(("CHECK!  " if ck>=0 else "")+("White" if P.side>0 else "Black")+" to move",RE if ck>=0 else DM)
def hint(a,b):
  rect(198,146,182,30,BG);ds(198,146,a,DM,"small");ds(198,160,b,DM,"small")
def endchk():
  if not ls:return ("CHECKMATE - "+("Black" if P.side>0 else "White")+" wins") if P.chk() else "STALEMATE - draw"
  k=tuple(P.b)+tuple(P.cs)+(P.side,);keys.append(k)
  if keys.count(k)>=3:return "DRAW - repetition"
  if P.hm>=100:return "DRAW - 50 move rule"
  if rules.cant(P.b,1) and rules.cant(P.b,-1):return "DRAW - no material"
  return ""
def flg(i):
  if rules.cant(P.b,-1 if i==0 else 1):return "DRAW - time vs no mate"
  return ("Black" if i==0 else "White")+" wins on time"
def domove(m):
  global sel,tg,lm,ck,res,ls,cur
  f,t,p=m;old=P.b[:];who=P.side;d={};hs.append((tm[0],tm[1]))
  for i in [sel,ck]+tg+lm:d[i]=1
  sel=-1;tg=[];P.make(m)
  if tl:
    i=0 if who>0 else 1;tm[i]+=inc;clk(i)
  for i in range(64):
    if old[i]!=P.b[i]:d[i]=1
  lm=[f,t];d[f]=1;d[t]=1;ck=P.b.index(6*P.side) if P.chk() else -1
  if ck>=0:d[ck]=1
  ls=P.legal();res=endchk()
  if not res and (not mode or P.side==ye):
    d[cur]=1;cur=52 if P.side>0 else 12;d[cur]=1
  for i in d:
    if i>=0:cell(i)
  ind()
  if not res:stat()
  ss()
def undo():
  global sel,tg,lm,ck,ls,cur
  n=2 if mode and P.side==ye else 1
  if len(P.st)<n or len(hs)<n:return
  old=P.b[:];d={}
  for i in [sel,ck,cur]+tg+lm:d[i]=1
  sel=-1;tg=[]
  for i in range(n):
    P.unmake();t=hs.pop()
    if keys:keys.pop()
  tm[0]=t[0];tm[1]=t[1];lm=list(P.st[-1][0][:2]) if P.st else []
  ck=P.b.index(6*P.side) if P.chk() else -1;ls=P.legal();cur=52 if P.side>0 else 12
  for i in range(64):
    if old[i]!=P.b[i]:d[i]=1
  for i in lm+[ck,cur]:d[i]=1
  for i in d:
    if i>=0:cell(i)
  clk(0);clk(1);ind();stat();ss()
def askp(ms):
  i=0;od=(5,4,3,2)
  while 1:
    say("",TX)
    for j in range(4):ds(200+j*36,80,("["+"QRBN"[j]+"]") if j==i else " "+"QRBN"[j]+" ",GD if j==i else TX,"small")
    ss();k=wk()
    if k==LEFT:i=(i-1)%4
    elif k==RIGHT:i=(i+1)%4
    elif k==OK:return [m for m in ms if m[2]==od[i]][0]
    elif k==EXE:
      stat();return None
def press():
  global sel,tg
  o=[sel]+tg
  if sel>=0:
    ms=[m for m in ls if m[0]==sel and m[1]==cur]
    if ms:
      m=ms[0]
      if len(ms)>1:m=askp(ms)
      if m:domove(m)
      return
  if P.b[cur]*P.side>0 and cur!=sel:
    sel=cur;tg=[m[1] for m in ls if m[0]==cur]
  else:
    sel=-1;tg=[]
  for i in o+[sel]+tg:
    if i>=0:cell(i)
  ss()
def desel():
  global sel,tg
  o=[sel]+tg;sel=-1;tg=[]
  for i in o:
    if i>=0:cell(i)
  ss()
def pause():
  say("PAUSED",GD);hint("OK: resume    2: undo","0: leave to menu");ss()
  while 1:
    k=wk()
    if k==K0:return 1
    if k==K2:
      undo();say("PAUSED",GD);ss()
    elif k==OK or k==K1 or k==EXE:break
  hint(H[0],H[1]);stat();ss()
  return 0
def game():
  global P,sel,tg,cur,lm,ck,fl,res,keys,tm,tl,inc,ls,fc,ye,hs
  P=rules.Pos();sel=-1;tg=[];lm=[];ck=-1;res="";keys=[];hs=[];fc=0
  ye=me or (1 if randint(0,1) else -1);fl=1 if (mode and ye<0) else 0
  m,i=TC[cf[1]];tl=1 if m else 0;inc=i*1000;tm=[m*60000,m*60000]
  rect(0,0,12,192,BG);rect(12,0,180,2,BG);rect(12,182,180,10,BG);rect(192,0,192,192,BG);frm(12,2,180,180,FR)
  ds(198,3,"CHESS",AC,"medium");ds(198,20,("2 PLAYERS" if not mode else "vs BOT "+str(elo))+"  "+tname(),DM,"small")
  for i in (0,1):
    y=yy(i);box(198,y,180,40,PN,BR);ds(208,y+5,("WHITE","BLACK")[i]+((" (you)" if (ye>0)==(i==0) else " (bot)") if mode else ""),DM,"small")
  for i in range(8):
    ds(X0+i*C+8,183,"abcdefgh"[7-i if fl else i],DM,"small");ds(3,Y0+i*C+6,str(i+1 if fl else 8-i),DM,"small")
  hint(H[0],H[1]);cur=12 if fl else 52;ls=P.legal()
  for i in range(64):
    cell(i)
    if i&7==7:ss()
  clk(0);clk(1);ind();stat();ss()
  last=now();rep=0;pk=0;dsp=[-1,-1]
  while not res:
    t=now();dt=t-last;last=t
    if dt<0:dt=0
    if tl:
      i=0 if P.side>0 else 1;tm[i]-=dt
      if tm[i]<=0:
        tm[i]=0;clk(i);res=flg(i);break
      s=(tm[i]+999)//1000
      if s!=dsp[i]:
        dsp[i]=s;clk(i);ss()
    if mode and P.side!=ye:
      say("Thinking...",DM);ss()
      m=BM.pick(P,elo);t=now();bi=0 if ye<0 else 1
      if tl:
        tm[bi]-=t-last
        if tm[bi]<=0:
          tm[bi]=0;clk(bi);res=flg(bi);break
      last=t;domove(m);continue
    k=gk()
    if k==pk:rep+=1
    else:rep=0
    pk=k
    if not k or rep:continue
    if k==OK:
      press();last=now()
    elif k==EXE:desel()
    elif k==K1:
      if pause():return
      last=now()
    elif k==K2:
      undo();last=now()
    elif k==UP or k==DOWN or k==LEFT or k==RIGHT:
      s=63-cur if fl else cur;r=s>>3;c=s&7
      if k==UP:r=max(0,r-1)
      elif k==DOWN:r=min(7,r+1)
      elif k==LEFT:c=max(0,c-1)
      else:c=min(7,c+1)
      s=r*8+c;n=63-s if fl else s
      if n!=cur:
        o=cur;cur=n;cell(o);cell(n);ss()
  say(res,GD);hint("OK: back to menu","");ss();k=0
  while k!=OK and k!=EXE:k=wk()
def main():
  global mode,me,elo,BM
  load()
  while 1:
    if menu():sets()
    else:
      r=setup()
      if r:
        mode,me,elo,BM=r;game()
if orbit is None:
  rect(0,0,384,192,BG);ds(70,88,"orbit.py missing - game locked",RE,"small");ss()
else:
  main()
