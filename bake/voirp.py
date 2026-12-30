import sys;from pix import *;from persos import perso;from troupe import T;from multiprocessing import Pool
def f(k):
    W=rendre('h_'+k,[(a,perso(p,**T[k])) for a,p in((0,.25),(90,.25))],64*4,.8384,.735,8);return list(pixels(W,4,24,.6))
if __name__=='__main__':
    N=sys.argv[2].split(',') if len(sys.argv)>2 else list(T)
    with Pool(2) as p:R=p.map(f,N)
    planche([x for r in R for x in r],16,z=2).save(sys.argv[1]);print(len(N))
