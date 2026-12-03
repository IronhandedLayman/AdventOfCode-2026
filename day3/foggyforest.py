#!/usr/bin/env python

def read_puzzle_input():
    with open("puzzle_input.txt","r") as f:
        return [x.strip() for x in f]

def count_squares(treemap):
    ans=0
    rwid, cwid = len(treemap), len(treemap[0])
    for r in range(rwid):
        for c in range(cwid):
            if treemap[r][c]=="#":
                for dr in range(1,min(rwid-r, cwid-c)):
                    if treemap[r][c+dr]=='#' and treemap[r+dr][c]=='#' and treemap[r+dr][c+dr]=='#':
                            ans+=1
    return ans

def count_rotated_squares(treemap):
    ans=0
    rwid, cwid = len(treemap), len(treemap[0])
    for r in range(rwid):
        for c in range(cwid):
            if treemap[r][c]=="#":
                for r2 in range(r,rwid):
                    for c2 in range(c+1,cwid): # c==c2 prohibited as it would overcount reg squares
                        dr, dc = r2-r, c2-c
                        if treemap[r2][c2]=="#":
                            r3, c3 = r2+dc,c2-dr
                            if r3>=0 and r3<rwid and c3>=0 and c3<cwid and treemap[r3][c3]=="#":
                                r4, c4 = r3-dr, c3-dc
                                if r4>=0 and r4<rwid and c4>=0 and c4<cwid and treemap[r4][c4]=="#":
                                    ans+=1
    return ans
            

def main():
    print(f"Part 1:{count_squares(read_puzzle_input())}")
    print(f"Part 2:{count_rotated_squares(read_puzzle_input())}")

if __name__=="__main__":
    main()
