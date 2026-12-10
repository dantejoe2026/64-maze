import os
d=open('/input/'+os.listdir('/input')[0],'rb').read().split()
t=d[0];i=1;o=[]
for _ in range(int(t)):
 r=int(d[i]);c=int(d[i+1]);i+=2;w=c+2;g=bytearray(b'#'*(w*(r+2)));s=e=0
 for k in range(r):
  v=d[i];i+=1;g[(k+1)*w+1:(k+1)*w+1+c]=v;j=v.find(b'S')
  if j>=0:s=(k+1)*w+1+j
  j=v.find(b'E')
  if j>=0:e=(k+1)*w+1+j
 g[s]=35;f=[s];a=-1;n=0
 while f and a<0:
  n+=1;x=[];A=x.append
  for p in f:
   q=p-1
   if g[q]!=35:
    if q==e:a=n;break
    g[q]=35;A(q)
   q=p+1
   if g[q]!=35:
    if q==e:a=n;break
    g[q]=35;A(q)
   q=p-w
   if g[q]!=35:
    if q==e:a=n;break
    g[q]=35;A(q)
   q=p+w
   if g[q]!=35:
    if q==e:a=n;break
    g[q]=35;A(q)
  f=x
 o.append(str(a))
open('/output/'+os.listdir('/input')[0][:-2]+'out','w').write('\n'.join(o))
