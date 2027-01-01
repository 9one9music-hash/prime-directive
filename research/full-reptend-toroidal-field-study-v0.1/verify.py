"""Exact modular checks and numerical verification of the antipodal embedding."""
import csv
import math
from pathlib import Path
PRIMES = [7,17,19,23,29,47,59,61,97,109,113,131,149,167,179,181,193,223,229,233]
def is_prime(p): return p>1 and all(p%d for d in range(2,math.isqrt(p)+1))
def states(p):
    assert is_prime(p)
    r=1; observed=[]
    for i in range(p-1):
        observed.append((i,r,10*r//p));r=10*r%p
    assert r==1 and len({r for _,r,_ in observed})==p-1
    return observed
def point(i,r,p):
    u=math.tau*i/(p-1);v=math.tau*r/p
    return ((1.65+.64*math.cos(v))*math.cos(u),(1.65+.64*math.cos(v))*math.sin(u),.64*math.sin(v))
def main():
    with Path('reptend_states.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['prime','phase_index','remainder','digit','bipolar_numerator','bipolar_denominator'])
        for p in PRIMES:
            seq=states(p);L=p-1;k=L//2;maxerr=0
            for i,r,d in seq:
                j,r2,d2=seq[(i+k)%L]
                assert r+r2==p and d+d2==9 and (2*d-9)==-(2*d2-9)
                a,b=point(i,r,p),point(j,r2,p)
                maxerr=max(maxerr,math.hypot(*(x+y for x,y in zip(a,b))))
                w.writerow([p,i,r,d,2*d-9,9])
            assert maxerr<1e-12
            print(f'p={p:3d} L={L:3d} PASS max coordinate residual={maxerr:.3e}')
    print('20/20 passed; exact integer checks and numerical geometric checks.')
if __name__=='__main__':main()
