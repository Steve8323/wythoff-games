# When a skipped Wythoff gap has to return

**Abstract.** We give two sufficient conditions for eventual unit gaps in Fraenkel’s many-heap Wythoff game. The conditions compare offsets in smaller games with a lower bound on how many gaps are already lost forever. At fixed total 21, a numerical form of the first argument and a finite elimination of local patterns together settle 757 of the 792 lists using data through a lower coordinate of 2,000 in the new lists. We also bound how often gaps must return in a hypothetical failure at the smallest offset difference allowed by ordered play. These are conditional results. The unrestricted conjecture remains open here.

## 1. The difficulty with a long run of consecutive gaps

A move reduces one heap by any positive amount, or removes a nonzero vector of nonnegative amounts whose bitwise XOR is zero. The player taking the last token wins. Fix the starting sizes of all but two heaps as a list K. Moves may reduce those heaps. Write (xₙ,yₙ) for the losing pairs in the other two heaps, with 0 ≤ xₙ ≤ yₙ, in increasing order of xₙ from rank zero.

Each coordinate has one losing mate. A second mate would be connected to the first by a single reduction. For existence, each reduction that changes the prescribed heaps permits only finitely many exclusions of the remaining coordinate, by induction on the prescribed total. Without a losing mate, large values would have no move to a loss. Equal reductions of the last two heaps preclude repeated gaps. Thus we may enumerate by taking the least unused x and then the smallest gap that avoids used coordinates, used gaps and moves to losses in smaller lists. [The construction and offset proof](source/prior/background/theorem.md) give the details.

A list is **ordered** if dₙ = yₙ − xₙ eventually increases by exactly one at each step. This is the indexing convention of [Sun and Zeilberger, §3](https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y2004_p225.pdf#page=5) for the three-heap problem. [Fraenkel, §4.3](https://library.slmath.org/books/Book70/files/1002.pdf#page=16) gives the general move rule and the original formulas. Earlier work already provides sufficient conditions in three heaps and analyzes golden-ratio approximations. We ask how the losing pairs in smaller lists restrict **returns to skipped gaps**.

For example, gaps 5, 7, 8, 9, 6 would involve a jump over 6 and a later return to 6. The three consecutive values in the middle give no warning of the return. A gap that is skipped can also stay missing forever. Precisely distinguishing those two cases motivates the following test.

## 2. A test using the smaller lists

A strict predecessor J results from decreasing one or more fixed heaps in K by a positive total, then discarding zeros and sorting. Assume every strict predecessor is ordered. Write φ = (1+√5)/2. In each predecessor let h count all missing nonnegative gaps and δ indicate whether a pair of equal heaps occurs. The lower endpoint at each sufficiently large gap d satisfies

```
aⱼ(d) = φd + cⱼ + eⱼ(d)
cⱼ = 1 − δ − 2h,     distance of eⱼ(d) to [−1,0] → 0.
```

This follows by counting all coordinates before the next free x, [as proved in the offset lemma](source/prior/background/theorem.md). Along a one-token reduction between two ordered lists the offset increases by at least three.

Let p be the smallest predecessor offset obtained by taking one token from K. In the current list K let h₀ count gaps already proved permanently missing, and let δ₀ be one if a diagonal pair has already appeared, zero otherwise. For each omission one can check a full period of XOR moves to smaller losses, using a power of two larger than the XOR of any fixed-heap reduction. Increasing the last two reductions by that period preserves their XOR. Merely failing to see a gap does not count.

```
D₀ = p − 1 + δ₀ + 2h₀
B  = min over i ≠ j of c(K − eᵢ − eⱼ) − p
```

Here eᵢ denotes a unit reduction of fixed heap i. Both chosen heaps must be positive. B gives a **deadline**. For large gaps d, any losing pair in K has to satisfy

```
x ≤ φd + p + B − 1 + o(1).                               (1)
```

Indeed, at or beyond the lower endpoint for d in the minimizing predecessor, remove one token from each selected fixed heap and equal amounts from the two remaining heaps. This reaches a loss by an XOR-zero move. Strict integer separation gives the minus one in (1). A separately proved integer B satisfying (1) can replace the formula, including with only one positive fixed heap.

**Theorem 1.** Under the ordered-predecessor assumption, each row suffices for eventual order of K, independently of the number of fixed heaps.

| Certified offset difference | Deadline |
|---|---|
| D₀ ≥ 4 | B ≤ 15 |
| D₀ ≥ 3 | B ≤ 7 |

Three examples show the scope. The early quantities use computations through x = 2,000 in K. The column D uses the eventual offset determined separately from a longer window. [Reproduce the examples](source/examples.py).

| K | p | h₀ | δ₀ | D₀ | D | B |
|---|---:|---:|---:|---:|---:|---:|
| (1,3,8) | −77 | 40 | 1 | 3 | 3 | 7 |
| (1,12) | −74 | 39 | 1 | 4 | 4 | 13 |
| (2,15) | −105 | 54 | 0 | 2 | 4 | 16 |

The last list eventually has 55 missing gaps and offset −109. Even its true difference D = 4 leaves the two-heap deadline 16 outside both rows. A [separate longer window](source/prior/start20.txt) proves order in this case. A better deadline could still exist.

## 3. Where the bounds come from

The proof has a counting part and a local part. This section derives the numerical obstruction. The linked appendices give the full arguments for the remaining cases.

The deadline bounds the displacements xₙ − φn and dₙ − n. The key step is to consider the last jump before an arbitrary cut. Any already skipped gap that later returns must lie within a bounded distance of the jump’s lower coordinate divided by φ. One side follows from the largest fresh gap the smaller lists can block, the other from (1). Distinctness bounds the number of such gaps. [The counting proof, §6](source/prior/dense.md) and the [displacement clarification](source/deadline-review.md) then give the stated bounds. In particular, only finitely many gaps are permanently missing, and any temporary omission has bounded lifetime.

Let h now denote the true number of permanent omissions in K. Set c = 1 − δ − 2h and D = p − c ≥ D₀. From now on index both lists from i = n+h. Write zᵢ for the sorted upper endpoints, Eᵢ = xᵢ − φi − c and G for the limit superior of the number of temporary gaps open immediately after an assignment. If G = 0 we have order. Let U and L be the limiting upper bounds of the positive parts of Eᵢ and −1−Eᵢ respectively.

At a large integer cut, the two first uncounted indices sum to the cut plus 1−c, since the lists are complementary apart from a possible diagonal. Comparing with the two ideal lists of floors gives the [reflection identity](source/prior/wythoff/periodicity.md). A discrepancy across a cut in one list forces an opposite discrepancy in the other. Its size changes by a factor of φ. In particular,

```
φU = limsup max(φ²i + c − 1 − zᵢ, 0)
φL ≤ U + G.
```

Consider G ≥ 2 and D ≥ 4. At a jump j reaching g open holes the chosen gap is j+g. The fresh gap just below it could only be blocked by a smaller list. Removing M fixed tokens shifts that target gap by at most M and increases its offset by at least D+3(M−1). The weakest lower bound is at M = 1. Jumps reaching G occur arbitrarily late because temporary gaps have bounded lifetimes. Thus

```
Eⱼ ≥ φg + D − 2φ − 1 − o(1)
U ≥ u = φG + D − 2φ − 1.
```

At a subsequence realizing the first reflection identity, some upper endpoint at most zᵢ comes from a rank s with gap at least i. There are too few smaller available gaps to supply every one of the first i−h+1 endpoints. Set k = i−s. Comparing the lower bound on Eₛ with xₛ+i ≤ zᵢ gives

```
k ≥ k₀ = ceil(u − (u+G)/φ²).
```

Here k ≥ 2, and the jump bound rules out a jump at s. At least k gaps below i were still outstanding immediately before s. Let j be the last preceding jump and w = s−j. The smallest such gap is at most j+g−k and returns after s. Its deadline bounds w from above. The error E can fall by at most 1/φ per rank, bounding w from below. Passing to constant integer subsequences gives

```
w + 1 ≤ B + φ(2−k)
w ≥ w₀ = ceil(φ(D−2φ+φu))
B ≥ ceil(w₀ + 1 + φ(k₀−2)).                             (2)
```

[The full derivation](source/wythoff/deadline.md) records the strict inequalities and rounding. For (D,G) = (4,2), (5,2), (6,2) the respective lower bounds on B are 11, 15 and 21. Both parameters increase the bound weakly.

For D ≥ 4 and B ≤ 15 only a few possibilities survive. The [one-hole proof](source/wythoff/origin.md) rules out G = 1 by tracing ordered discrepancies to earlier ones. The [boundary argument](source/deadline-review.md) handles (4,3) and (5,2) together. Equality there forces a move to a loss with variable removals 13 and 12 and a one-token fixed reduction. The [two-hole analysis](source/wythoff/two.md) and [remaining suffix argument](source/wythoff/four.md) dispose of (4,2), splitting according to whether U reaches 3φ−1. The latter proof first bounds the number of exceptional stretches and then excludes their persistence. It requires no assumption about the density of returns.

## 4. What the finite computation proves

At D = 3 and B ≤ 7, [the shorter deadline argument](source/wythoff/deadline.md) forces G ≤ 1. The remaining obstruction consists of blocks that skip a gap j, use j+1 and successive fresh gaps, then return to j. Record the offsets of the lower endpoints from the first lower endpoint, and sort the corresponding upper offsets. The deadline and the parity of one-token XOR attacks bound the distance between the starting and returning lower coordinates by seven. Only finitely many offset lists fit.

The [block calculation](source/wythoff/tiles.md) keeps each list together with an interval of possible starting errors. Two adjacent blocks can persist only if every coordinate absent from one list is supplied by a compatible sequence of blocks from the opposite list. The test allows extra possibilities at boundaries. Any pattern recurring infinitely often has both recurrent neighbors and recurrent complementary covers arbitrarily far out. Inductively, it must survive every round.

| Round | States | Allowed adjacencies | States with a skipped gap |
|---:|---:|---:|---:|
| 0 | 1,280 | 27,008 | 997 |
| 1 | 479 | 2,451 | 196 |
| 2 | 346 | 1,370 | 80 |
| 3 | 247 | 766 | 19 |
| 4 | 194 | 548 | 0 |

The [original enumeration](source/wythoff/tiles.py) uses outward rational bounds. A [second implementation](source/tiling_audit.py) uses exact quadratic floors and an independent search for covers. It reproduces these counts, and also eliminates every exceptional block at a coarser resolution in five rounds. No recurring skipped gap remains. Together with §3 this proves Theorem 1.

## 5. What a failure would have to look like

Count by Q(T) every return to a smaller gap than one previously used, with lower coordinate x below T.

**Theorem 2.** Assume ordered strict predecessors, bounded displacements of the lower coordinate and gap, and **actual D = 3**. Exactly one alternative holds.

1. The gaps eventually increase by one.
2. For an integer q ≥ 1, Q(T) = (q/2) log base φ of T + O(1).
3. Q(T) grows at least as fast as a positive constant times (log T)² for all sufficiently large T.

This result needs no short deadline. Positive lower density immediately implies the third bound. In the remaining case, a [first persistent sequence of jumps](source/wythoff/origin.md) obeys j′ = j + floor(φj) + 2 at every second scale. The indices grow by a factor approaching φ². Each such sequence accounts for half a base-φ logarithm of returns up to bounded error. The [isolation proof](source/wythoff/fast.md) forces either finitely many such sequences or bounded waiting between extractions of additional ones. In the latter case their accumulated contribution after m scales is at least quadratic in m.

These alternatives constrain a potential failure. No genuine failing list is known from this work. The [illustrative construction](source/prior/wythoff/travelling.md) changes the initial conditions and an earlier list, so it cannot serve as a counterexample.

## 6. Reproducing the argument

The [source guide](source/README.md) includes proof dependencies, internal review notes and replay commands. At total 21, the [classification program](source/wythoff/apply.py) applies (2) at G = 2 together with the one-hole result. It certifies 741 lists. The short-deadline calculation handles 16 more. The [longer check](source/wythoff/late.txt) covers all 35 remaining lists and independently rechecks those 16. All use the [certified earlier offsets](source/prior/README.md).

The computational result is conditional on the mathematical arguments above and in the appendices. The program checks finite cases and the arithmetic of the classification. It does not certify the asymptotic arguments by itself. The central unresolved step is to control the offset and deadline in every possible first failing list, or to find an argument which bypasses those conditions.
