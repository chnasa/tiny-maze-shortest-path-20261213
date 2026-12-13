import os
f=os.listdir('/input')[0];t=open('/input/'+f,'rb').read().split()[1:];o=open('/output/'+f[:-2]+'out','w')
while t:
 r,c=map(int,t[:2]);g=bytearray(b'#'*c+b'#'.join(t[2:2+r])+b'#'*c+b'#');t=t[2+r:];q=[g.index(83)];d=0;a=-1
 while q and a<0:
  n=[]
  for p in q:
   for x in p-1,p+1,p+~c,p-~c:
    if g[x]^35:
     if g[x]==69:a=d+1
     g[x]=35;n+=x,
  q=n;d+=1
 print(a,file=o)