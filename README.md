Advent of Code 2026
-------------------

# Summary

All of my solutions for Advent of Code 2026, with varying levels of commentary.
The last couple of years have been unlucky for me, as I was crazy sick in 2024
and I think I was trying to make presents in 2025 with limited success. All
solutions are recorded alongside their example inputs. AI:0 for all of this, and
that should go without saying, but that also includes any harnesses I may build
while working on this, which will also be included in this repo, as per
tradition.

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
