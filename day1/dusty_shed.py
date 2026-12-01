#!/usr/bin/env python

from collections import defaultdict

def read_puzzle_input():
    with open("./puzzle_input.txt","r") as f:
        return [int(x.strip()) for x in f]

def main():
    print(f"Part 1: {part_1()}")
    print(f"Part 2: {part_2()}")

def part_1():
    return top_k(read_puzzle_input(),3,True)

def part_2():
    return top_k(read_puzzle_input(),3,False)

def top_k(inp:list[int],k: int, order: bool)->int:
    hist = defaultdict(int) 
    res = []
    for a in inp:
        hist[a]+=1
    for key in hist:
        res.append((hist[key],key))
    res = sorted(res,reverse=order)
    ans = 1
    for i in range(k):
        ans *= res[i][1]
    return ans

if __name__=='__main__':
    main()
