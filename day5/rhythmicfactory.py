#!/usr/bin/env python

from os import read
import sys

# each button below represented as a closure as interpreted from the input
def append(val):
    def _app(inp):
        return inp*10+val
    return _app

def times(val):
    def _times(inp):
        return inp*val
    return _times

def divide(val):
    def _divide(inp):
        return inp//val
    return _divide

def atob(valfrom, valto):
    def _repa(inp):
        if inp==0:
            return valto
        ans=0
        pos=1
        while inp>0:
            d=inp%10
            inp = inp // 10
            if d != valfrom:
                ans+=d*pos
            else:
                ans+=valto*pos
            pos*=10
        return ans
    return _repa

# no closures here because params do not change
def oct(val):
    pos=1
    ans=0
    while val>0:
        d=val%8
        val=val//8
        ans+=d*pos
        pos*=10
    return ans

def bksp(val):
    return val//10

# from a button string, return a closure representing the action of the button
def opIt(btnstr):
    rmbrak=btnstr[1:-1]
    if rmbrak=="bksp":
        return bksp
    elif rmbrak=="oct":
        return oct
    elif rmbrak[0]=="*":
        return times(int(rmbrak[1:]))
    elif rmbrak[0]=="/":
        return divide(int(rmbrak[1:]))
    elif "->" in rmbrak:
        return atob(int(rmbrak[0]),int(rmbrak[-1]))
    else:
        return append(int(rmbrak))

# now assemble the list of button functions
def read_puzzle_input():
    inp=None
    with open("./puzzle_input.txt", "r") as f:
        inp="".join([x.strip() for x in f])
    return [opIt(s) for s in inp.split()]

# walking globals (should have been a class, lol

mkr = {}
count=0
sumof=0
ops = []
def walkit(at, dist):
    global count, sumof
    if at in mkr and mkr[at]>=dist:
        return
    if at not in mkr:
        count+=1
        sumof+=at
    mkr[at]=dist
    if dist==0:
        return
    for op in ops:
        nval=op(at)
        if nval<10000:
            walkit(nval,dist-1)

def main():
    sys.setrecursionlimit(15000)
    global ops, count, mkr, sumof
    ops = read_puzzle_input()
    count = 0
    mkr = {}
    sumof=0
    walkit(0,3)
    print(f"Part 1: {sumof}")
    count = 0
    mkr = {}
    sumof=0
    walkit(0,10000)
    print(f"Part 2: {sumof}")

if __name__=="__main__":
    main()
