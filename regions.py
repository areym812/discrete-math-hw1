def regions(a,b,c,p,q,r,N):
    lo = max(0,p+q-a,p+r-b,q+r-c)
    hi = min(p,q,r,N-a-b-c+p+q+r)
    for t in range(lo,hi+1):
        yield (a-p-q+t,b-p-r+t,c-q-r+t,p-t,q-t,r-t,t,N-a-b-c+p+q+r-t)

