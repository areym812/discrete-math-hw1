import re
from itertools import product

def powerset(x):
    y=x
    while True:
        yield y
        if not y: break
        y=(y-1)&x

def subset(x,y): return x & ~y == 0
def size(x): return x.bit_count()

def parse(s):
    tokens=re.findall(r'[A-Za-z]+|[^\s]',s.translate(str.maketrans('∪∩∖△¬∆','|&-^~^')))
    i=0
    prec={'|':1,'^':2,'-':3,'&':3}
    def peek(): return tokens[i] if i<len(tokens) else ''
    def fail(msg): raise ValueError(f'{msg}, токен {i+1}: {peek() or "конец строки"}')
    def expr(p):
        nonlocal i
        t=peek()
        if t=='(':
            i+=1
            left=expr(1)
            if peek()!=')': fail('Нужна )')
            i+=1
        elif t=='~':
            i+=1
            arg=expr(4)
            left=lambda env,U: U^arg(env,U)
        elif t.isalpha() and t.isascii():
            i+=1
            left=lambda env,U: env[t]
        else: fail('Ожидалось множество, дополнение или (')
        while prec.get(peek(),0)>=p:
            op=peek()
            i+=1
            right=expr(prec[op]+1)
            fn={'|':int.__or__,'&':int.__and__,'-':lambda a,b:a&~b,'^':int.__xor__}[op]
            left=lambda e,u,l=left,r=right,f=fn:f(l(e,u),r(e,u))
        return left
    tree=expr(1)
    if peek(): fail('Лишний символ')
    return tree

def check(eq,n,fast=False):
    if n<0 or eq.count('=')!=1: raise ValueError('Нужно n≥0 и одно равенство')
    l,r=map(parse,eq.split('='))
    names=sorted(set(re.findall('[A-Za-z]+',eq)))
    m=min(n,1) if fast else n
    U=(1<<m)-1
    for count,values in enumerate(product(range(U+1),repeat=len(names)),1):
        e=dict(zip(names,values))
        if l(e,U)!=r(e,U):
            return False,count,{k:{i+1 for i in range(m) if v>>i&1} for k,v in e.items()}
    return True,count,None

