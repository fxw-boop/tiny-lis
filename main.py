import glob,bisect;f,=glob.glob('/input/*');a=map(int,open(f).read().split());next(a);w=open(f'/output/{f[7:-2]}out','w')
for n in a:
 d=[]
 while n:n-=1;x=next(a);d[(i:=bisect.bisect(d,x-1)):i+1]=x,
 print(len(d),file=w)