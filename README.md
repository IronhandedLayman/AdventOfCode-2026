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
