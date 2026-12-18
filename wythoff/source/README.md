# Reproducing the Wythoff window theorem

Use Python 3.10 or later, a C++17 compiler available as `c++`, and a shell in this directory. The programs use only standard libraries. Keep assertions enabled. Both commands run serially, compile into a temporary directory, and leave the supplied records untouched.

```sh
python3 -BS check.py
python3 -BS check.py --full
```

The quick run checks that the recorded lists exhaust the specified families, compares offsets and omission counts on overlaps, and reconstructs 67 lists through a lower coordinate of 60,000. A separate memoized game tree applies the move rule to 3,485 queries with at most three fixed heaps of total through eight, lower coordinate through nine and upper through twelve. It also tests a recursive query against 1,000 withheld entries for K = (1,1). The residue sweep uses the stored one-heap table in this mode.

The full run additionally regenerates every row from the game rules. It requires byte equality with all recorded data and the enumeration log before accepting the sweep. It withholds and recovers 12,000 additional entries for K = (61) and checks the pair at gap 10⁴⁰. A summary row is a reproducibility target. The actual move and window checks occur inside the executables.

## Two enumerators

[The direct solver](independent.cpp) generates the partitions of each total by descending parts. For equal starting heaps it only needs one assignment per multiset of removals. It tries both orientations of every relevant target by allowing signed target gaps. It checks the two actual removals for nonnegativity and their XOR for equality to the fixed reduction XOR. The separate one-heap case leaves the pair unchanged.

All reduction XORs are below 32. Every shift occurs among the first 32 residues. The program retires a gap once the last 32 possible starts all have XOR witnesses and checks the coverage again at the final start. It validates its compressed lookup against the raw table at construction. A rejection filter takes the minimum observed difference between a lower coordinate and floor(φ times its gap) in blocks of 128 gaps. A target gap can differ by at most 21, so the same and neighboring blocks cover every target. The floor can drop by at most ceil(φ times the removal XOR). If the proposed x lies below even this bound there is no possible hit. Every finite test uses integer arithmetic, with φ enclosed by 1618033988/10⁹ and 1618033989/10⁹ for outward comparisons.

The [direct data](rows.txt) contain 3,506 lines. Each has the fixed heaps joined by dots (0 means empty), offset c, omission count h, diagonal flag δ, window start s, last gap F, lower endpoint a(F), four early counts, 100η, early local-period cover count, local period, then pairs x,y with x at most twelve. The four early counts are the frontier maximum gap, diagonal flag, assigned count and 32-residue cover count at x = 2,000. They are diagnostics. At the final cutoff the tolerance is 0.19 in 2,717 lists and 1.18 in 789 terminal lists where every predecessor still has strict separation. A prior trial with x through 50,000 and uniform tolerance 0.19 failed to certify (1,5,15). That trial was inconclusive. The [progress log](enumeration.log) records cumulative work at each fixed total.

[The second solver](exact.cpp) builds the same reductions through sets of triples consisting of a smaller list, the XOR, and the count of changed fixed heaps capped at two. For each possible signed shift v it checks the equivalent mask condition (i AND u) = (u+v)/2 on the first variable reduction i. It finds integer margins by signed squaring and uses the least power of two exceeding all removal XORs for retirement. The files [single](single.txt), [ones](ones.txt) and [mixed](mixed.txt) record the list, F, c, minimum difference from a one-token predecessor, h, greatest missing gap (−1 if none), s, 16η and status. The mixed table covers total through 13 and is an independent cross-check within the larger family.

The two implementations share the mathematical test. The direct enumeration of the 3,506 lists uses no deadline or recurrence classification of possible failures.

## Running individual stages

```sh
c++ -O2 -std=c++17 independent.cpp -o direct
./direct 21 60000 > regenerated.txt 2> progress.log
cmp regenerated.txt rows.txt
cmp progress.log enumeration.log

c++ -O2 -std=c++17 exact.cpp -o exact
./exact 61 1 61 420000 > regenerated-single.txt
./exact 1 128 128 140000 > regenerated-ones.txt
./exact 13 13 13 20000 > regenerated-mixed.txt
cmp regenerated-single.txt single.txt
cmp regenerated-ones.txt ones.txt
cmp regenerated-mixed.txt mixed.txt

c++ -O2 -std=c++17 cover.cpp -o cover
./cover < regenerated-single.txt
python3 -BS query.py ./exact single 61 10000000000000000000000000000000000000000
```

[The sweep](cover.cpp) checks integer squares for each proposed floor and sorts fractional parts of −φv by comparing signed floors of differences. At each breakpoint it deletes every witness with that shift, tests complete residue coverage, then restores that group with its post-breakpoint residues. At phase zero it has already initialized the correct right-hand floors. The last interval before wrap is covered by the preceding breakpoint. An uncovered residue at 821 establishes only a limitation of this test.

[The query tool](query.py) supports the three tables of the second solver. For example, use `mixed 1.1 123456789` after the executable argument to query gap 123456789 for K = (1,1). The output is the pair of variable coordinates or `None` for a missing gap. The requested gap is an integer at least zero.
