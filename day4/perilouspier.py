#!/usr/bin/env python

def read_puzzle_input():
    with open("puzzle_input.txt", "r") as f:
        return [x.strip() for x in f]

def shortest_repeating_barcode(partial):
    bc_symbols = "roygbv?"
    codes = [1,2,4,8,16,32,63]
    cv={}
    for i,x in enumerate(bc_symbols):
        cv[x]=codes[i]
    bm=[cv[x] for x in partial]
    for posslength in range(1,len(partial)):
        asf=[63 for _ in range(posslength)]
        for i,x in enumerate(bm):
            asf[i%posslength]=asf[i%posslength]&x
        poss=True
        for x in asf:
            if x==0:
                poss=False
        if poss:
            return posslength
    return len(partial) #fallthrough 


def main():
    puzzle_input = read_puzzle_input()
    print(f"Part 1: {sum(map(shortest_repeating_barcode,puzzle_input))}")
    joined_puzzle_input="".join(puzzle_input)
    print(f"Part 2: {shortest_repeating_barcode(joined_puzzle_input)}")


if __name__=="__main__":
    main()
