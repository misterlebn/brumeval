import sys;sys.path.insert(0,'.')
from pix import *;import importlib,outils
from multiprocessing import Pool
ZO=2
mod=importlib.import_module(sys.argv[1]);D=getattr(mod,sys.argv[2]);N=sys.argv[4].split(',') if len(sys.argv)>4 else list(D)
def f(n):
    fn,e,c=D[n];S=int(round(2*e/.0215/8)*8);outils.REPOS[0]=0;V=[(a,fn(p)) for a,p in((0,.25),(90,.25),(180,0))];outils.REPOS[0]=1;V+=[(-32,fn(0))]
    return list(pixels(rendre(n,V,S*4,e,c),4,22))
if __name__=='__main__':
    with Pool(2) as p: R=p.map(f,N)
    planche([x for r in R for x in r],8,z=ZO).save(sys.argv[3]);print(len(N))
