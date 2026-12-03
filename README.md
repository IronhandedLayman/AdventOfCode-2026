Advent of Code 2026
-------------------

# Summary

All of my solutions for Advent of Code 2026, with varying levels of commentary.
The last couple of years have been unlucky for me, as I was crazy sick in 2024
and I think I was trying to make presents in 2025 with limited success. All
solutions are recorded alongside their example inputs. AI:0 for all of this, and
that should go without saying, but that also includes any harnesses I may build
while working on this, which will also be included in this repo, as per
tradition. Also, I will push to my repository a day late, so that there are no
spoilers for anyone who wants to do the problems day of.

# Journal

## Day 1: Dusty Shed

This was a textbook problem as per most day 1 submissions. Really these first
problems exist because of the need to get people familiar with the format of how
AoC works. That also works for me; yesterday I woke up under the weather. Won't
go into details, as this is the world of AI and I am not really here to treat
this as any sort of a social network posting, outside of the fact that my brain
is still a bit frazzled and that may have affected the quality of the solution.

But, really not much to tell: read a file, make a histogram (I'm sure there is a
Python class for it, but I didn't bother to look it up). Used defaultdict to
make the collection easier (no need for null-checking), reversed the key/values,
sorted ascending and descending, and spit out the result. Not that hard.

## Day 2: Fulminating Farmland

Part 1 of this problem was well described, and was pretty much follow the
prescribed rules to get to the answer. One trick I used for this was to create a
small strip of `roygbv` so that I could get an accurate distance with two
`index()` calls so I didn't have to depend on quirky modulo math. To do this
with modulo, it would still require two `index()` commands to convert the
positions, then returning 6 if the two numbers were the same anyway, adding 6 if
the latter was less than the former... it would have been messier. seems
wasteful to do the check this way, but the string was short enough so *meh*.

Part 2 was interesting. The problem straight-up said that the longest distance
was achieved _greedily_ meaning at every step you always reached for the longest
distance you could. I wasn't immediately convinced that this was correct, but
went along with the reasoning. The best reordering would be to start with all of
the `r` instructions back to back (starting on `r`, that letter would be 6 away). Then
you would go to the furthest letter, and repeat that letter, then the furthest
letter and repeat that letter, and so on. Furthest letter would be 5 away
(=-1(mod 6)) so that means all the `r`s then all the `v`s, then `bgyo` (moving
backward in the rainbow. Assuming greedy works, this rearrangement would be
ideal. The rest is handled using a histogram (I really should look up in python
if it has a built-in histogram) then walking the histogram in that order to
recreate the program. That gave me the right answer.

## Day 3: Foggy Forest

Now things are getting interesting... I started with a naive approach, and hit a
couple of snags which were due to short-sightedness. Of course, I did this
during a lunch break with distractions, so that is my excuse LOL. The naive
approach still worked okay (O(n^3) in Part 1, O(n^4) in Part 2) due to fast
computers (even with Python). If memory serves, it only goes uphill from here.

For Part 1, you do a basic search based on the "upper-left" corner of the
square. At first I read the problem as counting the number of _rectatngles_ as
opposed to _squares_ so I overcounted lol. Funny enough, it costs less for the
square solution, but more careful bound checks for the size of the square. I am
guaranteed to have a unique count to normalize on upper-left corner and size.

Part 2 put a _twist_ on the puzzle. I first thought I would need to start
working out angle rotations, until I realized that instead of normalizing just
on the upper left corner, I normalize on a square where the edges pointe
clockwise and the identification is the combination of upper left coordinate and
vector that points to the fourth quadrant moving clockwise. That r,c to r+dr,
c+dc coordinate is bounded in the same way that I originally counted rectangles,
except we allow dr>=0 but dc>0 (including dc==0 would overcount squares with dr,
dc swapped). That worked, even if it was a bit fiddly to compute the other two
corners (even if it was all integer arithmetic, had to think about what to
add/subtract). Best way to think about it is to use complex numbers for the
dr,dc vector (as dc+dr*i) and multiply by -i to get the other three vectors.
Overcounted again on the first pass, but then a small correction got a correct
result.

