import os
from bisect import*
f,=os.scandir('/input')
*d,=map(int,open(f).read().split())
w=open('/output/'+f.name[:-2]+'out','w').write;i=1
while d[i:]:
 a=[]
 for x in d[i+1:i+(n:=d[i]+1)]:
  j=bisect(a,x-1);a[j:j+1]=x,
 i+=n;w(f'{len(a)}\n')
