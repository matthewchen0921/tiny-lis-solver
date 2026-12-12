import glob,bisect
p,=glob.glob('/input/*');w=open(p.replace('in','out'),'w').write
for s in[*open(p)][2::2]:
 d=[]
 for x in s.split():
  j=bisect.bisect_left(d,x:=int(x));d[j:j+1]=x,
 w(f'{len(d)}\n')