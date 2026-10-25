from casioplot import *
from random import randint
BG=(10,12,22)
GR=(57,255,20)
FD=(255,94,77)
WH=(240,244,250)
GY=(130,140,160)
CY=(0,200,255)
DV=(28,56,96)
S=8
C=30
R=21
OX=8
OY=8
K=6
TEMPO=60
D=(100,86,74,64,55,47,40,34)
KEYS={23:(-1,0),25:(1,0),14:(0,-1),34:(0,1)}
Z=[0,1,0]
PZ=[(270,166,"PAUSED",CY,"small")]
M=[
 (40,28,"SNAKE",GR,"large"),
 (60,96,"Start Game",WH,"medium"),
 (60,120,"Instructions",WH,"medium"),
 (40,164,"Up/Down  Left/Right  OK",GY,"small")
]
H=[
 (24,16,"HOW TO PLAY",CY,"medium"),
 (24,48,"Steer: arrow keys",WH,"small"),
 (24,66,"Eat coral food to grow",WH,"small"),
 (24,84,"Edges wrap around",WH,"small"),
 (24,102,"Hitting your tail ends",WH,"small"),
 (24,120,"the game",WH,"small"),
 (24,138,"EXE: pause",WH,"small"),
 (24,160,"OK / EXE: back",GY,"small")
]

def box(x,y,w,h,c):
  for j in range(y,y+h):
    for i in range(x,x+w):
      set_pixel(i,j,c)

def cell(p,c):
  box(OX+p[0]*S,OY+p[1]*S,S-1,S-1,c)

def put(L,on):
  for e in L:
    if on:
      draw_string(e[0],e[1],e[2],e[3],e[4])
    else:
      draw_string(e[0],e[1],e[2],BG,e[4])
  show_screen()

def num(y,o,v,c):
  draw_string(270,y,str(o),BG,"large")
  draw_string(270,y,str(v),c,"large")

def hud(sc,lv):
  num(28,Z[0],sc,WH)
  num(84,Z[1],lv,GR)
  Z[0]=sc
  Z[1]=lv

def md(v):
  return (60,144,"Level  < "+str(v)+" >",WH,"medium")

def wait(ks):
  p=getkey()
  while 1:
    k=getkey()
    if k!=p:
      if k in ks:
        return k
    p=k

def food(s):
  while 1:
    f=(randint(0,C-1),randint(0,R-1))
    if f not in s:
      return f

def pick(v):
  i=0
  put(M+[md(v)],1)
  while 1:
    c=[(40,96+24*i,">",CY,"medium")]
    put(c,1)
    k=wait((14,34,23,25,95,24))
    put(c,0)
    if k==14:
      i=i-1
      if i<0:
        i=2
    elif k==34:
      i=i+1
      if i>2:
        i=0
    elif i==2:
      u=v
      if k==23 and v>1:
        v=v-1
      if k==25 and v<8:
        v=v+1
      if u!=v:
        put([md(u)],0)
        put([md(v)],1)
    elif k==95 or k==24:
      put(M+[md(v)],0)
      if i==0:
        return v
      put(H,1)
      wait((95,24))
      put(H,0)
      put(M+[md(v)],1)

def turn(q,d,dx,dy):
  if len(q)>1:
    return
  if len(q)>0:
    g=q[-1]
  else:
    g=(dx,dy)
  if d==g:
    return
  if d[0]+g[0]==0 and d[1]+g[1]==0:
    return
  q.append(d)

def pause():
  put(PZ,1)
  wait((95,24))
  put(PZ,0)

def play(v):
  s=[(12,10),(13,10),(14,10)]
  dx=1
  dy=0
  sc=0
  q=[]
  lk=getkey()
  hud(0,v)
  for t in s:
    cell(t,GR)
  f=food(s)
  cell(f,FD)
  show_screen()
  n=D[v-1]*TEMPO
  while 1:
    for a in range(K):
      for b in range(n):
        pass
      k=getkey()
      if k!=lk:
        lk=k
        if k==95:
          pause()
        elif k in KEYS:
          turn(q,KEYS[k],dx,dy)
    if len(q)>0:
      d=q.pop(0)
      dx=d[0]
      dy=d[1]
    h=s[-1]
    mx=h[0]+dx
    my=h[1]+dy
    if mx<0:
      mx=C-1
    if mx>=C:
      mx=0
    if my<0:
      my=R-1
    if my>=R:
      my=0
    m=(mx,my)
    if m in s and m!=s[0]:
      break
    e=(m==f)
    if not e:
      cell(s.pop(0),BG)
    cell(m,GR)
    s.append(m)
    if e:
      sc=sc+1
      hud(sc,v)
      if len(s)==C*R:
        break
      f=food(s)
      cell(f,FD)
    show_screen()
  for t in s:
    cell(t,FD)
  show_screen()
  for a in range(TEMPO*1200):
    pass
  for t in s:
    cell(t,BG)
  cell(f,BG)
  show_screen()
  return sc

def over(sc,v):
  return [
   (40,40,"GAME OVER",FD,"large"),
   (40,80,"Score "+str(sc),WH,"medium"),
   (40,102,"Level "+str(v),GY,"small"),
   (40,128,"EXE  Play again",CY,"small"),
   (40,146,"OK   Menu",GY,"small")
  ]

def main():
  clear_screen()
  box(0,0,384,192,BG)
  box(OX-3,OY-3,C*S+5,1,DV)
  box(OX-3,OY+R*S+1,C*S+5,1,DV)
  box(OX-3,OY-3,1,R*S+5,DV)
  box(OX+C*S+1,OY-3,1,R*S+5,DV)
  put([(270,12,"SCORE",GY,"small"),(270,68,"LEVEL",GY,"small"),(270,124,"BEST",GY,"small"),(8,180,"Made by Amante de Cristo, using Claude.ai",(80,92,115),"small")],1)
  hi=[0,0,0,0,0,0,0,0,0]
  v=3
  hud(0,v)
  num(140,0,0,CY)
  while 1:
    v=pick(v)
    num(140,Z[2],hi[v],CY)
    Z[2]=hi[v]
    while 1:
      sc=play(v)
      if sc>hi[v]:
        hi[v]=sc
        num(140,Z[2],sc,CY)
        Z[2]=sc
      o=over(sc,v)
      put(o,1)
      k=wait((95,24))
      put(o,0)
      if k==24:
        break

main()
