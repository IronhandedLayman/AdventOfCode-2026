#!/usr/bin/env python

from collections import defaultdict

def read_puzzle_input():
    with open("./puzzle_input.txt","r") as f:
        return f.readline().strip()

def dist(bchar, echar):
    cols = "roygbvroygbv"
    bpos=cols.index(bchar)
    epos=cols.index(echar,bpos+1)
    return epos-bpos

def calc_robot_travel(program):
    pos="r"
    ans=0
    for x in program:
        ans+=dist(pos,x)
        pos=x
    return ans

def rearrange_longest(prog_in):
    hist = defaultdict(int)
    for x in prog_in:
        hist[x]+=1
    prog_out=""
    for lord in "rvbgyo":
        if hist[lord]>0:
            prog_out+=lord*hist[lord]
    return prog_out

def main():
    prog_in = read_puzzle_input()
    print(f"Part 1: {calc_robot_travel(prog_in)}")
    prog_out = rearrange_longest(prog_in)
    print(f"Part 2: {calc_robot_travel(prog_out)}")

if __name__=="__main__":
    main()
