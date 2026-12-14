import os
d=open('/input/'+os.listdir('/input')[0],'rb').read().split()
i=1;o=[]
for _ in range(int(d[0])):
 r=int(d[i]);c=int(d[i+1]);i+=2;w=c+2;g=bytearray(b'#'*(w*(r+2)));s=e=0
 for k in range(r):
  v=d[i];i+=1;p=(k+1)*w+1;g[p:p+c]=v
  if not s:
   j=v.find(b'S')
   if j>=0:s=p+j
  if not e:
   j=v.find(b'E')
   if j>=0:e=p+j
 g[s]=1;g[e]=2;f=[s];h=[e];df=de=0;a=-1
 while f and h and a<0:
  if len(f)<=len(h):
   df+=1;x=[];A=x.append
   for p in f:
    q=p-1;v=g[q]
    if v==46:g[q]=1;A(q)
    elif v==2:a=df+de;break
    q=p+1;v=g[q]
    if v==46:g[q]=1;A(q)
    elif v==2:a=df+de;break
    q=p-w;v=g[q]
    if v==46:g[q]=1;A(q)
    elif v==2:a=df+de;break
    q=p+w;v=g[q]
    if v==46:g[q]=1;A(q)
    elif v==2:a=df+de;break
   f=x
  else:
   de+=1;x=[];A=x.append
   for p in h:
    q=p-1;v=g[q]
    if v==46:g[q]=2;A(q)
    elif v==1:a=df+de;break
    q=p+1;v=g[q]
    if v==46:g[q]=2;A(q)
    elif v==1:a=df+de;break
    q=p-w;v=g[q]
    if v==46:g[q]=2;A(q)
    elif v==1:a=df+de;break
    q=p+w;v=g[q]
    if v==46:g[q]=2;A(q)
    elif v==1:a=df+de;break
   h=x
 o.append(str(a))
open('/output/'+os.listdir('/input')[0][:-2]+'out','w').write('\n'.join(o))
