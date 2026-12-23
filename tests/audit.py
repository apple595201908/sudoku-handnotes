"""Extract SVG boards and verify Sudoku solutions and candidate marks."""
from read import *
from collections import defaultdict,Counter
import sys
names=[r+c for r in 'ABCDEFGHI' for c in '123456789']
units=[{x for x in names if x[i]==n} for i in [0,1] for n in ('ABCDEFGHI' if i==0 else '123456789')]+[set(names[r*9+c+i*9+j] for i in range(3) for j in range(3)) for r in (0,3,6) for c in (0,3,6)]
peers={x:set.union(*(u for u in units if x in u))-{x} for x in names}
def candidates(g):
 return {x:set('123456789')-{g.get(y) for y in peers[x]} for x in names if x not in g}
def solve(g):
 if any(g[x]==g.get(y) for x in g for y in peers[x]):return
 if len(g)==81:yield g;return
 ca=candidates(g)
 x=min(ca,key=lambda x:len(ca[x]))
 choices=[(x,n) for n in sorted(ca[x])]
 if len(choices)>1:
  for u in units:
   for n in set('123456789')-{g.get(x) for x in u}:
    poss=[(x,n) for x in u-g.keys() if n in ca[x]]
    if len(poss)<len(choices):choices=poss
    if len(choices)<2:break
   if len(choices)<2:break
 for x,n in choices:yield from solve({**g,x:n})
def sig(g):return ''.join(g.get(x,'.') for x in names)
def short(d):return ' '.join(x+':'+''.join(sorted(d[x])) for x in sorted(d) if d[x])
G={};C={};R={};T={};S={};sols={};P={};issues=[]
def check(b,*a):
 if not b:issues.append(a);print('ERROR',*a)
for p,pg in enumerate(pages[1:],1):
 g={};c=defaultdict(set);red=defaultdict(set);teal=defaultdict(set);body=[]
 for e in pg.xpath('.//tspan'):
  a=e.getparent();size=a.get('font-size');n=e.text or '';color=a.get('fill')
  if size in ('13','13.5') and n in 'ABCDEFGHI123456789' and len(n)==1:continue
  if size in ['26.13','11.8'] and n in '123456789' and len(n)==1:
   X=float(e.get('x'));Y=float(e.get('y'))
   if size=='26.13': i=(Y+624.14)/39;j=(X-37.32162)/39
   else:i=(Y+642.35-13*((int(n)-1)//3))/39;j=(X-29.12363-13*((int(n)-1)%3))/39
   check(abs(i-round(i))<.04 and abs(j-round(j))<.04,p,'position',X,Y,n,i,j)
   x=names[round(i)*9+round(j)]
   if size=='26.13':check(x not in g,p,x);g[x]=n
   else:
    check(n not in c[x],p,x,n);c[x].add(n)
    if color=='#b32a31':red[x].add(n)
    if color=='#006960':teal[x].add(n)
  else:body.append(n)
 P[p]=''.join(body)
 if not g:continue
 G[p]=g;C[p]=c;R[p]=red;T[p]=teal
 ca=candidates(g)
 if sig(g) not in sols:
  it=solve(g);solution=next(it,None)
  check(solution is not None and next(it,None) is None,p,"NOT UNIQUE",sig(g));sols[sig(g)]=solution or {}
 S[p]=sol=sols[sig(g)]
 for x in red:check(sol.get(x) not in red[x],p,'red',x,red[x])
 if c:
  ds=set.union(*c.values())
  if len(ds)>1:ds=set('123456789')
  ex={x:v & ds for x,v in ca.items() if v&ds}
  check(c==ex,p,"candidates missing",short({x:ex[x]-c.get(x,set()) for x in ex}),'extra',short({x:c[x]-ex.get(x,set()) for x in c}))
 for x,ns in re.findall(r'([A-I][1-9])\(([1-9]+)\)',P[p+1] if p+1 in P else ''):pass
for p in P:
 for x,ns in re.findall(r'([A-I][1-9])\(([1-9]+)\)',P[p]):
  if p-1 not in G:continue
  a=candidates(G[p-1]).get(x,set())
  check(set(ns)==a if len(ns)>1 else ns in a,p,x,ns,a)
if __name__=='__main__':
 print(len(G),'boards',len(sols),'different',len(issues),'errors')
 for p in G:print(p,list(sols).index(sig(G[p])),len(G[p]),short(T[p]),'--',short(R[p]))
 assert not issues, issues
