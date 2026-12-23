from audit import *
def loc(g,u,n):
 return {x for x,v in candidates(g).items() if n in v and x in u}
def lows(g):
 return [(min(u),n,loc(g,u,n))for u in units for n in set('123456789')-{g.get(x) for x in u} if len(loc(g,u,n))<2]
for p in G:
 boxes=defaultdict(set)
 for e in pages[p].xpath('.//path'):
  if e.get('fill') not in ('#d1f2e9','#ffe2de'):continue
  a,b,c,d,f=map(int,re.findall('[0-9]+',e.get('d')))
  assert c-a==d-b==39 and a==f
  boxes[e.get('fill')].add(names[((614-b)//39)*9+(a-26)//39])
 check(boxes['#ffe2de']==set(R[p]),p,'pink',boxes['#ffe2de'],set(R[p]))
 check(boxes['#d1f2e9']==({8:{'D2'},16:{'A9'}}.get(p,set(T[p])-set(R[p]))),p,'teal',boxes['#d1f2e9'],set(T[p]))
 if p<=109:
  assert pages[p].xpath('.//a')[-1].get('href')=='#p'+str(p+1)
  assert pages[p+1].xpath('.//a')[-1].get('href')=='#p'+str(p)
print('advanced opening singles',lows(G[122]))
for start,end in [(111,121),(122,128)]:
 g=G[start].copy();sol=S[start];step=0
 for p in range(start+1,end):
  assert G[p]==g
  before=candidates(g)
  steps=re.findall(r'(\d\d)([A-I]\d)＝(\d)(本頁開始時就只剩 \d|原有 \d+，更新後只剩 \d|[A-I] 排的 \d 只能放這格|第 \d 欄的 \d 只能放這格|交替鏈排除 6，只剩 1)',P[p])
  assert len(steps)==5 and {t[1] for t in steps}==set(T[p])
  for k,x,n,why in steps:
   step+=1;assert int(k)==step and x not in g and sol[x]==n
   now=candidates(g)
   if '本頁' in why:check(before[x]=={n} and n==why[-1],p,x,why)
   elif '原有' in why:check(set(why.split(' ')[1].split('，')[0])==before[x] and n==why[-1] and now[x]=={n},p,x,why,now[x])
   elif '只能' in why:
    u=units[ord(why[0])-65] if '排' in why else units[8+int(why[2])]
    check(loc(g,u,n)=={x} and n==why.split('的 ')[1][0],p,x,why,loc(g,u,n))
   else:assert k=='01' and p==123 and x=='D6' and now[x]==set('16')
   g[x]=n
   if p in (123,124,125,126): print(k,x,n,' '.join(y+':'+''.join(sorted(candidates(g).get(y,[]))) for y in ['A1','E1','H4','H5']))
 assert G[end]==g==sol
 print('steps',step,'OK')
for p,src in zip(range(130,142,2),[12,23,36,66,53,87]):
 assert G[p]==G[p+1] and C[p]==C[p+1]
 a,b=sig(G[src])[::-1],sig(G[p]);m=dict(zip(a,b));assert len(m)==10==len(set(m.values())) and ''.join(m[x] for x in a)==b
 assert pages[p+1].xpath('.//a')[-1].get('href')=='#p'+str(src)
 assert {names[80-names.index(x)]:{m[n] for n in ns} for x,ns in R[src].items()}==R[p+1]
 print(p,src,m)
