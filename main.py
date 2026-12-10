from bisect import*
from glob import*
f=glob('/input/*')[0]
a=list(map(int,open(f).read().split()))
o=''
i=1
while i<len(a):
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  j=bisect_left(d,x)
  d[j:j+1]=x,
 i+=n;o+=str(len(d))+'\n'
open('/output/'+f[7:-3]+'.out','w').write(o)
