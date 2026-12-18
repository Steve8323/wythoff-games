# The single-hole case at margin three

**Theorem.** Assume the strict predecessors are ordered, D=3 and B≤7 in [the deadline notation](deadline.md). Then the slice is ordered. This excludes both logarithmic recurrence and faster recurrence, including positive lower density. The proof includes a finite exhaustive check on short integer words. It is independent of the first-chain analysis.

In fact the last section of the deadline proof gives G≤1. The proof here needs only that conclusion, bounded displacements, the stated deadline and the margin. As a consequence **D₀≥3 and B≤7** suffice for any number of fixed heaps. Use the general deadline bound for D≥4. Also, without *any* certified margin, B≤7 would require **D≤2 and positive lower density** in a failure. The latter follows from the margin argument in [Section 6](../prior/dense.md).

## 1. A finite list of possibilities

Write φ=(1+√5)/2 and γ=2−φ. Work far out on the shifted tail. As in [the one-hole argument](origin.md), the ranks split into ordinary singletons and disjoint packets. At a packet start j we skip gap j, assign j+1, then keep assigning the successive fresh gaps until assigning j at rank j+k. The gaps used by a block permute its own ranks. Sorting upper endpoints therefore never crosses a block boundary.

Set E=x_j−φj−c. A packet has two increasing words, the lower offsets from x_j and the sorted upper offsets from x_j+j. Write them as

    X=(0,X₁,…,X_k=t),
    Y=sort({X_i+i+1 : 0≤i<k} ∪ {t}).

A repeated upper coordinate is forbidden. A singleton has X=Y=(0). At the jump we have E≥γ−o(1) by the fresh-gap bound. At the return the deadline gives E+t≤9+o(1), hence t≤8. The following improvements are uniform as j tends to infinity.

* **Even t** requires E≥5−2φ−o(1). Otherwise the jump blocker removing M≥2 fixed tokens would require E≥3M−φM−1−o(1), already too large. A single token with unchanged variable heaps needs E≥2−o(1). A one-token target of gap j+1 needs even more. A one-token target of gap j−1 blocks x_j by an even nonnegative first reduction and therefore blocks x_j+t as well. This also excludes t=8.
* **Odd t≥5** requires E≥φ−1−o(1). Otherwise along a subsequence with fixed slack, a margin-three predecessor at gap j+1 has ideal lower endpoint φ+3−E above x_j. This difference lies strictly between 4 and 5 with fixed slack by E≥γ−o(1). Its actual lower endpoint is x_j+4 by the ordered error estimate. The return would reach it with reductions t−4 and t−5, an odd number and its even predecessor, whose XOR is one.

Let U,L be the limiting positive and negative lower strengths as in [the deadline proof](deadline.md). In every packet, for each position i of its upper word, the corresponding negative upper strength divided by φ is

    max(0, (φ²i−1−Y_i−E)/φ).

It is at most 1.293+o(1). To verify the constant, enumerate the subsets of 1 through t−1 as interior entries of X for t from 1 to 7, discard repeated uppers, and use the lower bound on E just obtained. There are respectively 0, 2, 2, 6, 10, 22 and 42 words. The integer inequalities are checked in the first loop of [tiles.py](tiles.py). At singletons the corresponding bound in the limit is L/φ. Reflection gives

    U ≤ max(1.293, L/φ),        L ≤ (U+1)/φ.

So U≤1.293, and eventually every rank has −2.43<E_i<1.30. All even t are now excluded. At an ordinary singleton E≤γ+o(1), because if E≥γ+ε for any fixed ε>0, the sharp predecessor at gap j−1 has ideal lower endpoint higher by 3−φ−E, strictly between zero and one with fixed slack. Its true lower endpoint would be x_j, forbidding gap j. At each packet all lower offsets also have to satisfy E+X_i−φi<1.30.

## 2. The complementary lists force each other's local patterns

Encode a block by its two words and the integer e=floor(100 E). Keep some excess bins at the boundaries. For an ordinary singleton take −243≤e≤39. For t=3 start at 38, and for t=5 or 7 start at 61. End the packet bins using the upper bound just proved at all offsets. Each state also records the block length m, the common number of entries of its words.

Two successive states with first words X and X' have lower origins separated by an integer b. We need

    1 ≤ b−max X ≤ 5,       E' = E+b−φm.

The upper bound follows since consecutive lower coordinates differ by less than φ+1.30+2.43<6. Retain an edge for every possible b and pair of bins under this relation, rounding outwards. The two words of the resulting pair of blocks are formed by appending the next lower word translated by b, or the next upper word translated by b+m. Call either concatenation W. Write d=0 for the lower test and d=1 for the upper test.

The origin for W is C=x_j+d j. Write l=min W and h'=max W. Across [C+l,C+h'] the opposite list occupies exactly the offsets absent from W. This holds because the only double-counted coordinate, if any, is the initial diagonal. Both lists use shifted ranks. At any sufficiently large integer cut A, the first uncounted ranks of the two lists sum to A+1−c, by counting all coordinates below A including the diagonal correction.

At C+l the first uncounted rank of our list is j. If an entry of the complementary word with zero-based index i lies at index k within a block of the opposite list, that block starts at rank

    J=C−j−c+r,     r=1+l+i−k.

Write dx for the offset from C to the other block's own word origin x_J+(1−d)J. The value of dx is the required entry minus the k-th entry of that word. Substituting J gives the other block's lower error

    F = x_J−φJ−c = dx−(φ+1−d)r−(φ−d)E.

This formula permits testing both directions with the same routine. The unknown absolute rank and the offset c cancel. For the first tile allow all left overhangs, rejecting any earlier entry on the tested interval. For every subsequent tile start at its first entry. Require all contained entries to match in order, allowing a right overhang only at the end. For each tile try all bins of F allowed by the original bin of E. Require consecutive tiles to have a surviving edge. The test can keep extra possibilities, since the choices of E within its bin need not be identical for different tiles. It cannot remove a genuine cover.

## 3. Why four finite rounds settle the infinite tail

Retain an edge only if both of its words admit the complementary cover above using the preceding round's states and edges. Then discard states with no incoming or no outgoing retained edge and discard edges incident on them. This is a necessary-condition calculation. For rigor, consider the states and edges that occur infinitely often in the actual tail. There are only finitely many others and they eventually disappear. Every complementary interval of a sufficiently late block is itself late because J grows as j/φ or φj up to a bounded error. Hence the infinitely recurring states and edges must survive every round by induction, including the incoming and outgoing tests.

The check uses 1618033988/10⁹<φ<1618033989/10⁹, verified by the defining quadratic. All floor bounds use integer division and the appropriate end of this interval. In particular the bin endpoints for 100F are bounded using e+1 for the lower endpoint and e for the upper. Both possible boundary floors are included.

| Round | Surviving states | Surviving edges |
|---:|---:|---:|
| 0 | 1,280 | 27,008 |
| 1 | 479 | 2,451 |
| 2 | 346 | 1,370 |
| 3 | 247 | 766 |
| 4 | 194 | 548 |

After round 4 **every surviving state is an ordinary singleton**. All 100 bins from the classical error interval [−1,0) still survive. An infinite sequence of packets would repeat at least one packet state infinitely often, a contradiction. This proves the theorem. Run `python3 -BS wythoff/tiles.py` from the archive root for the complete finite part.
