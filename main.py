import bisect,glob
f,=glob.glob('/in*/*')
w=open(f'/output/{f[7:-3]}.out','w').write
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):
  d[(j:=bisect.bisect(d,x)):j+1]=x+1,
 w(f'{len(d)}\n')