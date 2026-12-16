# bot2.py - bots for elo 801-1600 (levels 900..1600, steps of 100)
try:
  from random import randint
except ImportError:
  def randint(a,b):return a
from rules import *
LIM=(250,400,600,900,1300,1800,2400,3200)  # search budget (nodes) per level; lower = faster bot
nd=0;lim=0
def srch(p,d,a,z):
  global nd
  nd+=1
  if nd>lim:raise ValueError
  if d<1:return ev(p.b)*p.side
  b=p.b;L=[(abs(b[m[0]])-abs(b[m[1]])*10,m) for m in p.pm()];L.sort();L=[x[1] for x in L]
  best=-99999
  for m in L:
    if abs(b[m[1]])==6:return 9000+d
    p.make(m);s=-srch(p,d-1,-z,-a);p.unmake()
    if s>best:best=s
    if best>a:a=best
    if a>=z:break
  if best==-99999:return 0
  return best
def pick(p,elo):
  global nd,lim
  L=p.legal()
  if len(L)==1:return L[0]
  if elo>=1000:
    for m in L:
      if p.mate1(m):return m
  lim=LIM[(elo-900)//100];nz=(1700-elo)//10;n=len(p.st);b=p.b
  L=[(abs(b[m[0]])-abs(b[m[1]])*10,m) for m in L];L.sort();L=[x[1] for x in L];best=L[0];nd=0
  try:
    for d in range(1,6):
      a=-99999;bm=None
      for m in L:
        p.make(m);s=-srch(p,d-1,-99999,-a)+randint(0,nz);p.unmake()
        if s>a:
          a=s;bm=m
      best=bm;L.remove(bm);L.insert(0,bm)
  except ValueError:
    while len(p.st)>n:p.unmake()
  return best
