#!/usr/bin/env python

import math

DIR=[(0,1),(1,0),(0,-1),(-1,0)]

def readPuzzleInput():
    with open("./puzzle_input.txt") as f:
        al = {} 
        for x in f:
            nodestr, linkstr = x.strip().split("-")
            node=int(nodestr)
            links=set(int(y) for y in linkstr.split(","))
            if node not in al:
                al[node]=links
            al[node] = al[node].union(links)
            for x in al[node]:
                if x not in al:
                    al[x]=set()
                al[x].add(node)
        return al

def findcenter(al):
    dal={}
    start=None
    for x in al:
        dal[x]=set(y for y in al[x])
        if start is None and len(dal[x])==2:
            start=x
    if start is None:
        return None #fallthrough bad case
    passno=1
    prevsize=len(dal)
    # print(f"starting with {prevsize=}") 
    while len(dal)>1:
        ltr = set(x for x in dal if len(dal[x])!=4)
        #print(f"---- {len(ltr)=}")
        for x in ltr:
            for y in dal[x]:
                if y in dal and x in dal[y]:
                   dal[y].remove(x)
            del dal[x]
        #print(f"--pass {passno}: size {len(dal)}")
        if prevsize==len(dal):
            break
        else:
            prevsize=len(dal)
        passno+=1
    return [x for x in dal][0] 

def degrees(al):
    hist = {}
    for x in al:
        l = len(al[x])
        if l not in hist:
            hist[l]=0
        hist[l]+=1
    return hist

def coordinate(al):
    c = findcenter(al)
    sidelength = int(math.sqrt(len(al)))+3
    ans = []
    rans = {}
    for i in range(sidelength):
        ans.append([])
        for j in range(sidelength):
            ans[i].append(None)
    ans[21][21]=c
    rans[c]=(21,21)
    firstfour=sorted(al[c])
    for d,dt in enumerate(DIR):
        ans[21+dt[0]][21+dt[1]]=firstfour[d]
        rans[firstfour[d]]=(21+dt[0],21+dt[1])
    for j in range(sidelength-2):
        for x in range(1,sidelength-1):
            for y in range(1,sidelength-1):
                if ans[x][y] is None:
                    possNeighbors=[]
                    locs=[]
                    for d in DIR:
                        if ans[x+d[0]][y+d[1]] is not None:
                            possNeighbors.append(ans[x+d[0]][y+d[1]])
                            locs.append((x+d[0],y+d[1]))
                    if len(possNeighbors)==2:
                        candidates=al[possNeighbors[0]].intersection(al[possNeighbors[1]])
                        for cc in candidates:
                            if cc not in rans:
                                rans[cc]=(x,y)
                                ans[x][y]=cc
                                break
                elif ans[x][y] is not None:
                    unclaimed = [c for c in al[ans[x][y]] if c not in rans]
                    if len(unclaimed)==1:
                        for d in DIR:
                            if ans[x+d[0]][y+d[1]] is None:
                                ans[x+d[0]][y+d[1]]=unclaimed[0]
                                rans[unclaimed[0]]=(x+d[0],y+d[1])
                # both cases fulfilled
                # across all y
            # across all x
        # repeated enough times to mark all neighbors
    return rans

def orient(idToCoord):
    # The light with ID 1 goes at coordinates 47,30.
    # The light with ID 2 goes at coordinates 29,59.
    # The light with ID 3 goes at coordinates 56,35.
    # Step 1: translation
    dx,dy = 47-idToCoord[1][0],30-idToCoord[1][1]

    # Step 2: reflection
    tid2 = (idToCoord[2][0]+dx,idToCoord[2][1]+dy) # translate ID 2 to some point around ID 1
    # two possibilities for each coordinate:
    # 1. flipped across the axis
    # 2. aligned with the axis
    xflip, yflip = False, False
    if tid2[0]!=29:
        xflip = True
        # assert a flip can put it in the right spot
        assert(47*2-tid2[0]==29)
    if tid2[1]!=59:
        yflip = True
        # again, assert a flip correct the coordinate
        assert(60-tid2[1]==59)

    # Step 3: rotation. I don't think I need this part?

    # Step 4: work out every point and return
    ans={}
    for i in idToCoord.keys():
        tid=(idToCoord[i][0]+dx,idToCoord[i][1]+dy)
        if xflip:
            tid = (47*2-tid[0],tid[1])
        if yflip:
            tid = (tid[0],30*2-tid[1])
        ans[i]=tid
    return ans

def main():
    al = readPuzzleInput()
    #print(f"{al=}\n{degrees(al)=}")
    center = findcenter(al)
    print(f"Part 1: {center}")
    idToCoord = coordinate(al)
    # print(f"ID 1 at {idToCoord[1]}, ID 2 at {idToCoord[2]}, ID 3 at {idToCoord[3]}, ID 2026 at {idToCoord[2026]}")
    orientCoord = orient(idToCoord)
    print(f"Part 2: {orientCoord[2026]}")


if __name__=="__main__":
    main()
