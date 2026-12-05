from fractions import Fraction as Q
from itertools import permutations

W, V = 'AABCAB', 'ABABAC'  # W is a rotation of ABAABC
l, h = Q('9.2172455034'), Q('9.2172455036')

def gaps(w,c):
    t = [i for i,x in enumerate(w) if x==c]
    return [(j-i)%6 or 6 for i,j in zip(t,t[1:]+t[:1])]

def phase(gs,r):
    A,B,C,D = 1,0,0,1
    for g in gs:
        A,B,C,D = r*A+r*g*C,r*B+r*g*D,A+(r+g)*C,B+(r+g)*D
    a,b = Q(0),r
    for _ in range(72):
        p=(a+b)/2
        if C*p*p+(D-A)*p-B <= 0: a=p
        else: b=p
    out=[]
    for g in gs:
        out.append((a,b))
        a,b = r*(a+g)/(r+a+g),r*(b+g)/(r+b+g)
    return out

def cost(w,r):
    a=b=0
    for c in 'ABC':
        gs=gaps(w,c)
        for g,(p,q) in zip(gs,phase(gs,r)):
            a+=g*p+g*(g-1)//2; b+=g*q+g*(g-1)//2
    return a/6,b/6

def deriv(w, l, h):
    lo=hi=0
    for c in 'ABC':
        gs=gaps(w,c)
        coeff=[]
        for g,(p,_),(_,q) in zip(gs,phase(gs,l),phase(gs,h)):
            coeff.append(((l/(l+q+g))**2,(h/(h+p+g))**2,
                          ((p+g)/(h+p+g))**2,((q+g)/(l+q+g))**2))
        A,B,C,D=1,1,0,0
        for a,b,c,d in coeff:
            A,B,C,D=a*A,b*B,a*C+c,b*D+d
        assert 0<=A<=B<1
        u,v=C/(1-A),D/(1-B)
        for g,(a,b,c,d) in zip(gs,coeff):
            lo+=g*u; hi+=g*v
            u,v=a*u+c,b*v+d
    return lo/6,hi/6

def diff(v,w): return v[0]-w[1],v[1]-w[0]

def display(name,I,n):
    a,b=(x*10**n for x in I)
    print(name,a.numerator//a.denominator,-((-b.numerator)//b.denominator),'times 10^(-%d)'%n)

if __name__ == '__main__':
    for r,n in [(l,16),(h,16),(Q(10),12)]:
        I=diff(cost(V,r),cost(W,r)); display(str(r),I,n)
        assert (I[0]>0 if r==l else I[1]<0)
    I=diff(deriv(V,l,h),deriv(W,l,h)); display('derivative',I,9)
    assert I[1]<0
    words=sorted({min(w[i:]+w[:i] for i in range(6)) for w in permutations('AAABBC')})
    print('representatives:', [''.join(w) for w in words]); assert len(words)==10
    margin=min(cost(w,l)[0] for w in words if ''.join(w) not in [W,V])-max(cost(w,h)[1] for w in [W,V])
    display('other-class margin lower bound enclosed in', (margin,margin), 6)
    assert margin>Q(1,200)
    P=lambda r:1-30*r-73*r*r+30*r**3
    print('polynomial endpoint values:',P(Q(31,1000)),P(Q(4,125)))
