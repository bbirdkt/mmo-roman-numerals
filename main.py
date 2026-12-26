import os
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0];n=f[:-3]
T=['','M','MM','MMM'];H=['','C','CC','CCC','CD','D','DC','DCC','DCCC','CM'];X=['','X','XX','XXX','XL','L','LX','LXX','LXXX','XC'];U=['','I','II','III','IV','V','VI','VII','VIII','IX']
d={}
for a in range(4):
 for b in range(10):
  for c in range(10):
   for e in range(10):
    if(a or b or c or e):
     r=T[a]+H[b]+X[c]+U[e];v=1000*a+100*b+10*c+e;d[str(v)]=r;d[r]=str(v)
open(o+'/'+n+'.out','w').write(chr(10).join(d.get(s.strip(),'INVALID')for s in open(i+'/'+f).read().splitlines()if s.strip()))
