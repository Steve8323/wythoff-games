# Internal review of the packet elimination

## Wythoff at D=3, B≤7

The [deadline review](deadline-review.md) checks the reduction to at most one outstanding temporary gap. I checked the next step by rederiving the coordinate bounds and writing [a second verifier](tiling_audit.py) without importing the original tile generator, rounding routines or recursive cover search.

At a jump j write E=x_j−φj−c and let t be the start difference on return. We have E≥2−φ−o(1) and E+t≤9+o(1) from the blocking and deadline estimates. If t is even, a blocker removing a single fixed token and reaching gap j−1 at the jump would also block the return, by parity. All remaining blockers require E≥5−2φ−o(1), excluding t=8. If t is odd and at least 5, then E below φ−1 by fixed slack would place the sharp margin-three predecessor at gap j+1 exactly four cells above x_j. It would be reachable on the return. Thus E≥φ−1−o(1) in this case. The t=3 case needs its own weaker bound.

I enumerated subsets of offsets 1 through 7 via binary masks. For a packet with starts X from zero through t the sorted uppers relative to x_j+j are the shifted starts X_i+i+1 before the return plus t itself. Sorting never exchanges entries between packets because their gaps permute consecutive, disjoint rank intervals. The number of shapes without upper collision is 0, 2, 2, 6, 10, 22, 42 by increasing t. For the upper at position i the strength divided by φ is bounded by the positive part of (φ²i−1−Y_i−E)/φ. Exact quadratic comparisons give the original bound 1.293. Ordinary singletons contribute at most L/φ and φL≤U+1. Solving U≤max(1.293,(U+1)/φ²) gives U≤1.293. This rules out every even t. At a singleton E above 2−φ by fixed slack forces a one-token hit at gap j−1, hence cannot persist.

**Checking the transfer formula.** For a concatenation of two blocks from one list let d=0 for lower or 1 for upper, C=x_j+d j and l the smallest offset. At the integer cut C+l the ranks of the two lists sum to C+l+1−c by complementarity. The first rank on the given side is j. If complementary entry number i is entry k of an opposite block, that block's first rank is J=C−j−c+1+l+i−k. With r=1+l+i−k and dx the displacement of its word origin from C, solving for its lower error gives

    d=0     F=dx−φ²r−φE
    d=1     F=dx−φr−E/φ.

Keeping l in this formula is essential for an upper word starting with offset 1. The verifier uses exact floors of signed integer multiples of φ from integer square roots. For each concatenation it advances a set of reachable opposite states across the missing cells. Both left and right overhangs are allowed. It requires a surviving adjacency from the previous state. It keeps all compatible bins even if different steps need different values within a bin, which only weakens the exclusion. The predecessor and successor tests are simultaneous. Every genuinely recurring edge must survive, since the ranks in a complementary cover also tend to infinity. This is the link from the finite calculation to the entire tail.

| Bins per unit | Round | States | Edges | Nonordinary states |
|---:|---:|---:|---:|---:|
| 100 | 0 | 1,280 | 27,008 | 997 |
| 100 | 1 | 479 | 2,451 | 196 |
| 100 | 2 | 346 | 1,370 | 80 |
| 100 | 3 | 247 | 766 | 19 |
| 100 | 4 | 194 | 548 | 0 |
| 64 | 0 | 822 | 17,674 | 641 |
| 64 | 5 | 116 | 320 | 0 |

The original counts match exactly. The coarser run also eliminates all nonordinary states. In both runs the bins for the classical error interval [−1,0) all survive. The conclusion requires ordered strict predecessors, the margin and the deadline. No finite check here demonstrates those hypotheses universally.
