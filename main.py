import glob#wall-padded flat BFS
t=open(glob.glob("/input/*")[0],"rb").read().split();o=[];p=1
for _ in range(int(t[0])):
 r,c=int(t[p]),int(t[p+1]);p+=2;g=b"#"*(c+2)
 for x in t[p:p+r]:g+=b"#"+x+b"#"
 g+=b"#"*(c+2);p+=r;w=c+2;s=g.find(83);e=g.find(69);g=bytearray(g);g[s]=35
 f=[s];d=0;a=-1
 while f and a<0:
  d+=1;n=[]
  for x in f:
   for y in(x-w,x+w,x-1,x+1):
    if y==e:a=d
    elif g[y]!=35:g[y]=35;n+=[y]
  f=n
 o+=[str(a)]
open("/output/"+glob.glob("/input/*")[0].split("/")[-1].rsplit(".",1)[0]+".out","w").write("\n".join(o)+"\n")
