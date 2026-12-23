"""Verify technique examples, proof conditions, and complete practice sequences."""
from steps import *
from itertools import product
def U(u):
 if u in 'ABCDEFGHI' and len(u)==1:return units[ord(u)-65]
 if u.startswith('b'):return units[17+int(u[1])]
 return units[int(u)+8]
def places(p,n,u,*xs):
 a=loc(G[p],U(u),n);check(a==set(xs),p,u,n,xs,a)
def cand(p,**kw):
 for x,v in kw.items():check(candidates(G[p])[x]==set(v),p,x,v)
def result(p,**kw):
 for x,v in kw.items():check(S[p][x]==v,p,x,v)
def after(p,**kw):
 for x,v in kw.items():check(candidates(G[p])[x]-R[p][x]==set(v),p,x,v)
assert sig(G[8])[27:36]=='7.8321564'
result(8,D2='9');cand(10,A7='124');cand(12,F4='9',D4='39',F7='2',F3='259')
result(12,F4='9',D4='3',A7='1',A9='9')
places(14,'1','A','A7');places(16,'9','b3','A9')
places(19,'2','b3','A7','A8','A9');places(21,'2','B','B1','B2')
after(19,A1='15');cand(21,B3='59',B5='1459',B6='145')
for p,u,xs,ns,hid in [(23,'b5','D4 F5','57',0),(25,'1','E1 H1','67',1),(27,'1','A1 B1 F1','125',0),(29,'b5','E4 E6 F6','239',1),(31,'8','D8 H8 A8 E8','4569',0),(33,'b1','A1 A2 B1 B2','3568',1),(133,'b5','F6 D5','35',0)]:
 a=set(xs.split());b=set(ns);ca=candidates(G[p]);assert len(a)==len(b) and a<=U(u)
 if hid:
  assert set.union(*(loc(G[p],U(u),n) for n in b))==a
  rem={x:ca[x]-b for x in a}
 else:
  assert set.union(*(ca[x] for x in a))==b
  rem={x:ca[x]&b for x in U(u)&ca.keys()-a}
 assert {x:v for x,v in rem.items() if v}==R[p]
for p,n,start,cols,fin in [(36,'7',['F','G'],'89',''),(38,'1',['C','D','I'],'123',''),(40,'1',['A','D','F','H'],'3789',''),(42,'5',['B','G'],'89','G7'),(44,'4',['F','I'],'15','F4'),(46,'3',['A','E','H'],'678','E4'),(48,'5',['B','D','E','I'],'1289','I7'),(50,'1',['C','D','b7'],'123',''),(135,'3',['C','D'],'12','')]:
 assert len(start)==len(cols)
 union=set.union(*(U(u) for u in start));assert len(union)==9*len(start)
 src=set.union(*(loc(G[p],U(u),n) for u in start))
 assert src==set(T[p]) and {x[1] for x in src-{fin}}==set(cols)
 for x,rem in R[p].items():assert x not in union and x[1] in cols and rem=={n} and (not fin or x in peers[fin])
cand(42,D9='145');cand(46,F7='12379');cand(48,G7='56')
for p,n,gr in [(53,'9','C:C4C6 G:G4G5'),(55,'5','D:D2D9 1:E1I1'),(57,'4','b8:G4G6I5 2:E2G2'),(59,'9','b4:E2F1 C:C1C2 3:B3I3'),(61,'5','D:D9D2 2:D2I2 b7:I1I2 1:I1E1'),(63,'6','2:E2I2 b4:E2F1 I:I2I7 F:F1F7 b7:I2H1 b9:I7H8'),(70,'1','2:H2I2'),(82,'2','I:I2I4 2:I2D2'),(82,'6','D:D2D6 b5:D6E4 4:E4I4'),(102,'6','A:A4A5'),(104,'6','A:A3A7A8 8:A8B8D8 b3:A7A8B8'),(139,'1','G:G4G6 C:C5C6')]:
 for z in gr.split():
  u,a=z.split(':');places(p,n,u,*re.findall('..',a))
result(63,I2='6',F1='6',H8='6')
after(66,G4='19');after(68,I2='2457');after(74,D6='1');after(80,H4='2');after(82,I4='45')
result(82,I2='2',D2='6',E4='6')
for p in [59,72,74,76,78,80]:
 chain=re.findall(r'([A-I]\d)\((\d)\)',P[p+1])
 if p==78:chain.append(chain[0])
 for i,((x,a),(y,b)) in enumerate(zip(chain,chain[1:])):
  if x==y:ok=a!=b and (i%2 or C[p][x]=={a,b})
  else:ok=a==b and y in peers[x] and (i%2 or any(loc(G[p],u,a)=={x,y} for u in units))
  check(ok,p,x,a,y,b,i)
 if p==80:assert chain[0]==chain[-1]
 elif p!=78:
  for t in [chain[0],chain[-1]]:
   for x,ns in R[p].items():
    for n in ns:assert t[0]==x and t[1]!=n or t[0] in peers[x] and n==t[1]
for p in (66,68,70,85,87,89,91,93,137,141):
 for x,ns in R[p].items():
  for n in ns:
   # Test only the diagram's focus cells and the target, with peer exclusions
   def complete(g,left):
    if not left:return p!=70 or '1' in (g['H2'],g['I2'])
    y=min(left,key=lambda k:len(C[p][k]))
    return any(complete({**g,y:z},left-{y}) for z in C[p][y] if all(g.get(q)!=z for q in peers[y]))
   assert complete({},set(T[p])) and not complete({x:n},set(T[p])),(p,x,n)
after(87,H1='7')
for p in [96,98,100,102]:
 rect=set(list(dict(re.findall(r'([A-I]\d)\((\d+)\)',P[p+1])))[:4])
 assert len(rect)==4 and all(len(u&rect) in (0,2) for u in units) and not rect&G[p].keys()
after(96,A8='2');after(98,C5='34');after(100,H8='1')
ca=candidates(G[104]);ca['A8'].remove('6')
assert all(len(v)==2 for v in ca.values())
for u in units:
 for n in set('123456789')-{G[104].get(x) for x in u}:assert sum(n in ca[x] for x in u&ca.keys())==2
g={**G[104],'A8':'6'}
assert candidates(g)['B8']=={'3'} and candidates(g)['D8']=={'4'}
g={**G[107],'H9':'9'}
for x,n in [('I7','2'),('G9','1'),('B9','2'),('F9','4'),('E8','9'),('D8','6'),('D7','7')]:
 assert candidates(g)[x]=={n};g[x]=n
assert not candidates(g)['F7']
after(107,H9='4')
templates=[''.join(x[1] for x in xs) for xs in product(*[[x for x in u if G[109].get(x)=='8' or '8' in C[109].get(x,set())] for u in units[:9]]) if all(len(set(xs)&u)==1 for u in units)]
print(templates)
assert sorted(templates)==sorted(re.findall(r'\d{9}',P[109]))
assert {x for x in C[109] if all(t[ord(x[0])-65]!=x[1] for t in templates)}=={'D3'}
result(131,D6='1',F6='7')
print('issues',issues)
assert not issues, issues
