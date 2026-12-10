import glob,bisect as b;f,=glob.glob('/input/*');w=open('/output'+f[6:-2]+'out','w').write
for l in[*open(f)][2::2]:
 t=[]
 for x in map(int,l.split()):j=b.bisect_left(t,x);t[j:j+1]=x,
 w(f'{len(t)}\n')