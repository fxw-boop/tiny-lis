import os,bisect
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
next(a);o=''
for n in a:
 d=[]
 for _ in range(n):
  x=next(a);i=bisect.bisect_left(d,x);d[i:i+1]=[x]
 o+=f'{len(d)}\n'
open('/output/'+f[:-3]+'.out','w').write(o)