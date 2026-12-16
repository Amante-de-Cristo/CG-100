# bot1.py - bots for elo 100-800 (steps of 100)
try:
  from random import randint
except ImportError:
  def randint(a,b):return a
from rules import *
def pick(p,elo):
  L=p.legal();sd=p.side
  if len(L)==1:return L[0]
  if randint(0,99)<84-elo//10:return L[randint(0,len(L)-1)]
  nz=70-elo//14;bs=-99999;bm=L[0]
  for m in L:
    if elo>=300 and p.mate1(m):return m
    p.make(m);s=ev(p.b)*sd
    if elo>=500 and att(p.b,m[1],p.side):s-=VAL[abs(p.b[m[1]])]*(elo-400)//800
    p.unmake();s+=randint(0,nz)
    if s>bs:
      bs=s;bm=m
  return bm
