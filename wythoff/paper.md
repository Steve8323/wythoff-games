# A finite test for eventual gap order in fixed-heap Wythoff

For a finite family of fixed-heap lists closed under reductions, every list has gaps that eventually rise by exactly one if and only if compatible finite windows exist, one per list, that together pass a test. No bound on the search for such windows is guaranteed. A computer check finds passing windows for 3,653 lists. A separate result gives bounded errors, with gaps possibly out of order, for any finite list of heaps of size at most 820. Neither result settles eventual order for unrestricted lists.

In three-heap Wythoff, fix one heap at 61 tokens. The gap 127,894 never appears among the losing positions. Yet every gap from 144,462 onward occurs, in order, exactly once. The two remaining heaps grow without limit, so no finite list of positions can show this by itself.

## The game and the question

A turn removes any positive number of tokens from one heap, or removes nonnegative amounts from several heaps whose bitwise XOR is zero. At least one token must go. The last player to move wins. Removing 1, 2 and 3 tokens from three heaps is legal because 1 XOR 2 equals 3. With two heaps, the second type of move removes equal amounts.

Fix a list K of heap sizes and let the final two sizes vary. "Fixed" describes how we group starting positions. A move may still reduce those heaps. Write the losing pairs as (xₙ, yₙ) with xₙ ≤ yₙ, ordered by increasing xₙ from rank zero. Keep every pair, including those with xₙ below the largest member of K. The gap is dₙ = yₙ − xₙ. A list is **ordered** if dₙ₊₁ = dₙ + 1 for all sufficiently large n.

This is the reindexed problem. [Fraenkel's Conjectures 9 and 10](https://library.slmath.org/books/Book70/files/1002.pdf#page=16) and [Nowakowski's problem A4](https://library.slmath.org/books/Book71/files/GONC6-04.pdf#page=7) display a formula with gap n. [Sun and Zeilberger, §3, pp. 229–230](https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y2004_p225.pdf#page=5) explicitly allow a finite initial segment and a change of indices. They proved the three-heap cases with a smallest heap through 10, already using periodic XOR attacks and tests on finite intervals. The relation between ordered gaps and golden-ratio approximations also has a substantial history, including [Sun's 2005 theorem](https://doi.org/10.1016/j.disc.2005.07.001).

### Why the index must shift

Take K = (1,1). The first pairs are as follows.

| Full rank | Lower heap | Upper heap | Gap |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 |
| 1 | 2 | 4 | 2 |
| 2 | 3 | 6 | 3 |
| 3 | 5 | 11 | 6 |
| 4 | 7 | 16 | 9 |
| 5 | 8 | 18 | 10 |

Exactly five gaps are permanently absent, and eventually dₙ = n + 5. Removing the first pair to impose the conventional x ≥ 1 changes the shift to six when counting from zero.

No unshifted formula can work under that convention. Gap zero lets us empty all four heaps. At gap one, remove (1,1,x−1,x−1) to reach the losing position (0,0,1,2). So every losing gap is at least two. Gaps are distinct, because equal reductions of the last two heaps connect any two pairs with the same gap. A tail with gap equal to rank would use all integers from some m onward. That leaves at most m−2 smaller admissible gaps for at least m−1 earlier pairs. Starting the rank at one fails too.

## The result

**Theorem 1.** Let a family of lists K be finite and closed under reducing any entries, ignoring zero entries and permutations. Every list in the family is ordered if and only if there exist finite windows, one for each list, such that every list passes the window test below against the windows chosen for its smaller lists. The theorem guarantees no bound on the search for these windows, and an arbitrary passing tolerance η chosen for a smaller list can obstruct the lists that reduce to it. Every ordered list in such a family has the following tail, where h counts missing nonnegative gaps, δ is one if gap zero occurs and zero otherwise, and φ = (1+√5)/2.

```
dₙ = n + h
c  = 1 − δ − 2h
xₙ = floor(φdₙ) + c + εₙ,     εₙ ∈ {−1, 0, 1}
```

**Computer-assisted corollary.** Three families pass the test. The finite cutoff applies to the smaller variable heap during verification. Each conclusion extends to arbitrarily large pairs.

| Fixed list after deleting zeros | Lists including empty | Finite cutoff | Data |
|---|---:|---:|---|
| Every partition of total at most 21 | 3,506 | 60,000 | [Windows](source/rows.txt) |
| One heap of size at most 61 | 62 | 420,000 | [Single heaps](source/single.txt) |
| At most 128 heaps of size one | 129 | 140,000 | [Unit heaps](source/ones.txt) |

The union has 3,506 + 40 + 107 = 3,653 members. For the first family alone the checker constructs 130,056,266 losing pairs and checks 190,295 permanent omissions. The counts alone guarantee nothing. The infinite conclusion comes from an induction on gaps.

## Counting and separation

Two facts carry the induction.

The first is counting. Every nonnegative integer belongs to exactly one losing pair. If gaps have arrived in order, the next free coordinate x is fixed by how many lower and upper endpoints lie below it. That pins x near φd, with an error controlled by earlier errors scaled by 1/φ.

The second is separation. The test requires each smaller list to have a sufficiently larger offset c. Its losing pair at any nearby gap then starts above x, out of reach of any move.

One threat remains, that a skipped gap might become available later. For a fixed gap d, an XOR move to a losing pair in a reduced list repeats when x increases to x+L, where L is a suitable power of two. So one full period of positions blocked by such XOR witnesses excludes a gap forever.

## Exact enumeration

With every heap but one prescribed, exactly one value of the remaining heap loses. Two such values would be joined by a one-heap move. For existence, induct on the sum of the prescribed heaps. If all are zero, the only losing value is zero. Otherwise each nonempty reduction of the prescribed heaps leads to a smaller prescription with one losing last value. The last heap either stays put or decreases by the XOR of the prescribed reductions, so only finitely many starting values are excluded. If no last value lost, a sufficiently large value could not reach a loss by changing either the prescribed heaps or just the last heap. It would itself lose.

By symmetry, every nonnegative integer is paired with a unique mate, with at most one diagonal pair. At the least unused coordinate x, try gaps d in increasing order. Skip used gaps and previously occupied x+d. Skip a candidate that has a move to a losing pair in a reduced list J. The first survivor is the true mate. The true mate passes all tests. A smaller survivor could not reach a loss within K either, since a reduction of x would use a previously paired coordinate, a reduction of x+d would need the true mate of x, and equal reductions would reuse a gap.

In an XOR move from K to J whose fixed-heap reductions have XOR u, the reductions i and j on the variable heaps must obey j = i XOR u. The signed gap of the target is

```
d + v,     v = i − (i XOR u) = 2(i AND u) − u.
```

Thus |v| ≤ u. If the sign changes, look up the reversed pair. A single fixed-heap reduction with the other heaps unchanged is a separate move. Every target's smaller coordinate is at most x, so the same cutoff serves all smaller lists.

Choose L a power of two exceeding every u. Once an XOR witness blocks a gap at x, increasing both variable reductions by L preserves their XOR because their high bits agree. A witness at every x in L consecutive positions therefore excludes that gap forever after. This argument does not use single-heap witnesses.

## The window test

For an assigned gap d, write a(d) for its lower endpoint and b(d) = a(d) + d. Process lists in increasing order of fixed total. In each list, run the enumeration through a last assigned gap F. A window for the list is a choice of F, a starting gap s and a positive rational η satisfying the three conditions below. The test passes when such windows exist for every list at once. Condition 3 depends on the windows chosen for smaller lists, so an arbitrary earlier η can obstruct a later list, and no bound on F is guaranteed.

1. F > 2 and 2 ≤ s < F. The final stretch consists of exactly the consecutive gaps s through F, in that order. Every earlier pair has gap below s and both endpoints smaller than the corresponding endpoints at s. Also b(s) < a(F).
2. Each missing gap below s has a permanent XOR witness in every residue, available by a(F). Count these gaps as h, set c = 1 − δ − 2h and require −1−η < e(d) < η for s ≤ d ≤ F, where e(d) = a(d) − φd − c.
3. For every fixed-heap reduction to J with XOR u, require F+1−u ≥ sⱼ and the separation below, using the already certified starting gap, offset and tolerance of J.

```
cⱼ − c > 1 + η + ηⱼ + φu.
```

## A passing window forces order

Try d = F+1. The next free coordinate x is at most a(F)+2, since upper endpoints above a(F) are at least two apart. Hence b(s) < x < b(F). Take t with b(t) < x < b(t+1). Exactly d−h lower endpoints and t+1−h upper endpoints lie below x. Subtracting the duplicated diagonal gives x = d+t+c. The integer inequalities on either side of x give

```
−1 − e(t+1)/φ  ≤  x − φd − c  ≤  (−1 − e(t))/φ.       (1)
```

So the proposed x stays in the error band, and its upper endpoint exceeds all earlier ones. A blocking target in J would have positive gap at least d−u and lower endpoint greater than φ(d−u)+cⱼ−1−ηⱼ. Separation puts that endpoint strictly above x, which is impossible even for a single fixed-heap reduction. All smaller gaps have been used or permanently excluded. So d is accepted, and the argument repeats indefinitely.

## Every ordered family passes

Suppose all lists are ordered. Each has finitely many missing gaps. Gaps are distinct, so at a late rank n in the unit-step tail the n preceding pairs carry exactly the dₙ − h gaps below dₙ that ever appear. This forces dₙ = n + h.

**Error band.** The same counting gives (1) far enough into any ordered tail. It contracts the distance to the interval [−1,0] by a factor at most 1/φ from the larger of the two earlier distances, so the distances are bounded. Both earlier indices tend to infinity, so the limit superior is zero. This proves εₙ ∈ {−1, 0, 1}. Away from any fixed neighborhood of integer values of φd, eventually a(d) = floor(φd)+c.

**Separation.** Let J result from removing one fixed token and put Δ = cⱼ − c. If Δ ≤ 2, choose m in {1,2} with the parity of Δ. The floor step from φ(d−1) to φd equals m infinitely often with both fractional parts bounded away from zero and one, by equidistribution of the multiples of irrational φ modulo one. At late such d,

```
a(d) − aⱼ(d−1) = m − Δ = i,     i even and nonnegative.
```

Removing one fixed token and i, i+1 variable tokens has XOR zero and joins two losses, a contradiction. So Δ ≥ 3. A reduction of M tokens gains at least 3M in offset while u ≤ M. Taking η = 3/16 throughout gives strict separation, since 1 + 2η + φ < 3.

**Witnesses.** Fix a missing gap d. Attacks from smaller lists are eventually periodic in x, since there are finitely many shifts and each has a fixed target if it exists. Attacks reducing just one fixed heap occur only finitely often for that gap. Suppose one residue had no eventual attack. The lower endpoint a(t) differs from floor(φt)+c only on a density-zero set of gaps t, by (1) and equidistribution. Applying equidistribution to φt/L gives the lower endpoints relative density 1/φ in each residue. Two translates of such sets intersect because 2/φ > 1. So there are arbitrarily late x of that residue with both x and x+d lower endpoints. There the gap d would be available before the much larger actual gap, contradicting the greedy rule. Each missing gap therefore has full periodic coverage.

Sufficiently long final stretches now meet all three conditions. This completes Theorem 1.

The criterion recognizes success. On an unordered family, a search for a passing window may run forever.

## Reproduction

The [source guide](source/README.md) explains the two C++ enumerators, exact arithmetic, data fields and a small independent game-tree comparison. In the source directory, run the following with Python 3.10 or later and a C++17 compiler.

```sh
python3 -BS check.py
python3 -BS check.py --full
```

The first command checks the stored summaries, recomputes 67 lists, compares 3,485 positions against the game rules, restores 1,000 withheld entries and runs the residue sweep, which pertains to Theorem 2 below. The second rebuilds every table. The [enumeration log](source/enumeration.log) records cumulative counts for totals zero through 21.

For an example far beyond the search range, [the gap query](source/query.py) with K = (61) and d = 10⁴⁰ gives the losing pair

```
x = 16180339887498948482045868343656381176754
y = 26180339887498948482045868343656381176754
```

It uses x = d+t+c. Equation (1) places t in a fixed-width interval about d/φ. The bracket b(t) < x < b(t+1) becomes a(t) < d+c ≤ a(t+1), so t is found recursively at progressively smaller gaps. Caching overlapping calls keeps a bounded number of arguments at each depth for a fixed list.

## A weaker bound for unlimited heaps

**Theorem 2.** For any finite K whose entries are at most 820, with no limit on their number, each of xₙ − φn, yₙ − φ²n and dₙ − n is bounded as n grows. The constants can depend on the entire list K.

This allows gaps to occur out of order. The proof rests on a deadline for each gap.

### The residue check for one heap

For 62 ≤ k ≤ 820, consider reductions of the fixed heap k to j from 0 through 61. Let L be the least power of two exceeding k. For each residue i of the first variable reduction, put u = k−j and v = i − (i XOR u). Write f for the fractional part of φd. When the target at gap d+v has its ordinary lower endpoint floor(φ(d+v))+cⱼ, it blocks the following residue of sufficiently large x.

```
x − floor(φd) ≡ i + cⱼ + floor(φv + f)     (mod L)
```

Here x ≥ φd+Cₖ suffices for a constant Cₖ, since every target has a bounded offset and only finitely many shifts occur. For large d, equation (1) allows deviations from the ordinary endpoint only arbitrarily close to the breakpoint f = {−φv}. Distinct shifts have distinct breakpoints. At each breakpoint, discard every witness using that shift and require the rest to cover every residue. These witnesses work on a neighborhood of the breakpoint. Between breakpoints all floors are constant, so the same checks cover the intervening intervals.

The [integer sweep](source/cover.cpp) passes through k = 820 over 329,011,328 residue and breakpoint combinations. At 821 it cannot certify residue 363 of x − floor(φd) modulo 1,024 at shift −280. This is a limit of the test, which uses only the first 62 target lists. In the passing range, every large gap that occurs starts at

```
x ≤ φd + O(1).                                             (2)
```

### From the deadline to bounded errors

Let A(t) and B(t) count lower and upper endpoints strictly below t. Let D(t) be one plus the largest gap assigned at a start below t, or zero if none. The number of unused gaps below D(t) is H(t) = D(t) − A(t). We prove Theorem 2 together with H(t) = O(1) and D(t) = t/φ + O(1) by induction on the fixed total. The ordered lists through one fixed heap of size 61 supply the initial cases.

With two or more positive fixed heaps, remove one token from each of two of them to obtain J. By induction H for J is bounded, so only finitely many gaps are missing forever. Every sufficiently large gap d occurs in J. By induction d = n + O(1) at its rank n, so the lower coordinate is φn + O(1) = φd + O(1). Any x at least that large could reach that loss by equal additional reductions of the variable heaps. So (2) holds for K too.

Call a gap d assigned at x a jump if d strictly exceeds D(x). At a jump,

```
d ≤ x/φ + O(1).
```

Any fresh gap at least D(x) has an unused upper endpoint. All gaps above x/φ plus a sufficiently large constant clear every smaller-list attack, by the induction bound for Dⱼ(x+1) and the bounded shift v. At a jump the greedy rule rejected d−1 ≥ D(x) despite its free upper endpoint, so d−1 cannot exceed that threshold.

At any cut, boundedly many holes already present can fill later. Take the last jump before the cut, at start p. All holes still present were open immediately after p and have gaps at most p/φ+O(1). Any large one that later fills has gap at least p/φ−O(1) by (2). Without a jump there are no holes.

Let U and V be the maxima of t/φ−A(t) and A(t)−t/φ over integer cuts from zero to T. Only a jump can increase H. At the last jump before t, at start p with gap d, the jump estimate gives H(p+1) = d − A(p) ≤ p/φ − A(p) + O(1), so H(t) ≤ U + O(1). For z = floor(t/φ), at most max(0,D(z)−(t−z)) starts below z can have uppers at least t, by distinctness of gaps. Consequently

```
B(t) ≥ min(A(z), t−z−H(z)) ≥ t/φ² − U − O(1).
```

Since A(t)+B(t) equals t up to the diagonal correction, V ≤ U + O(1). Conversely, choose the first w with w+A(w) ≥ t. Then w ≥ (t−V)/φ and A(w) ≤ t−w+1. Any pair starting at or after w and ending below t has gap below t−w ≤ D(w), so it fills a hole already open at w. Only boundedly many such pairs exist. Thus B(t) ≤ A(w)+O(1), giving U ≤ V/φ+O(1). These inequalities bound U, V and H. Hence D(t) = A(t) + H(t) = t/φ + O(1). Now A(xₙ) = n gives the lower-coordinate estimate. The bound on D gives the upper bound on the gap and (2) gives the lower bound. Adding the gap to the lower coordinate completes the induction.

## Limits

The corollary is computer-assisted and covers only the three listed families. The cases with one small fixed heap include known results. We have found no matching larger theorem in the cited literature. Theorem 2 still permits a sequence that swaps adjacent gaps infinitely often. The unrestricted eventual-order conjecture remains open here.
