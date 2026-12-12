import os,bisect
f,=os.listdir('/input')
a=map(int,open('/input/'+f).read().split())
next(a);w=open('/output/'+f[:-2]+'out','w')
for n in a:
 d=[]
 for _ in[0]*n:
  x=next(a);i=bisect.bisect_left(d,x);d[i:i+1]=x,
 print(len(d),file=w)