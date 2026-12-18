# When the gaps in Wythoff’s game settle down

In three-heap Wythoff, fixing one heap at 61 tokens makes the gap **127,894** disappear from the list of losing positions. Yet every gap from **144,462** onward occurs, in order, exactly once. How can a finite computation tell us that the list will never skip another number?

## Abstract

We give a necessary and sufficient finite test for eventual unit gap increments across any finite family of fixed heaps closed under reductions. The test succeeds for **3,653 distinct lists**, including every partition of at most 21 tokens. The two remaining heaps can grow without limit. A second argument gives bounded deviations from the golden-ratio lines for **any number of fixed heaps of size at most 820 each**. This second conclusion allows gaps to occur out of order. We leave the unrestricted eventual-order question open.

## 1. Which game and which conjecture?

A turn removes any positive number of tokens from one heap, or removes nonnegative amounts from several heaps whose bitwise XOR is zero. At least one token must go. The last player to move wins. For example, removing 1, 2 and 3 tokens from three heaps is legal because 1 XOR 2 equals 3. In a two-heap game the second type of move removes equal amounts.

Fix a list K of heap sizes and let the final two sizes vary. Calling K *fixed* describes how we group starting positions. A move may still reduce those heaps. Write the losing pairs as (xₙ, yₙ) with xₙ ≤ yₙ, ordered by increasing xₙ starting at rank zero. Keep every pair, including xₙ below the largest member of K. The gap is dₙ = yₙ − xₙ. A list is **ordered** if dₙ₊₁ = dₙ + 1 for all sufficiently large n.

This is the reindexed problem. [Fraenkel’s Conjectures 9 and 10](https://library.slmath.org/books/Book70/files/1002.pdf#page=16) and [Nowakowski’s problem A4](https://library.slmath.org/books/Book71/files/GONC6-04.pdf#page=7) display a formula with gap n. [Sun and Zeilberger, §3, pp. 229–230](https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y2004_p225.pdf#page=5) explicitly allow a finite initial segment and a change of indices. They proved the three-heap cases with a smallest heap through 10. Their work already uses periodic XOR attacks and tests on finite intervals. The relation between ordered gaps and golden-ratio approximations also has a substantial history, including [Sun’s 2005 theorem](https://doi.org/10.1016/j.disc.2005.07.001).

**Why the index matters.** Take K = (1,1) and impose the conventional x ≥ 1. Gap zero lets us empty all four heaps. At gap one remove (1,1,x−1,x−1), reaching (0,0,1,2), a losing position. Every losing gap is therefore at least two. Gaps are distinct because equal reductions of the last two heaps connect any two pairs of the same gap. An eventual tail with gap equal to its unshifted rank would use all integers from some m onward. That leaves at most m−2 smaller admissible gaps for at least m−1 earlier pairs. Even starting the rank at one fails.

The actual ordered tail illustrates the correction. The first pairs for K = (1,1) are

| Full rank | Lower heap | Upper heap | Gap |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 |
| 1 | 2 | 4 | 2 |
| 2 | 3 | 6 | 3 |
| 3 | 5 | 11 | 6 |
| 4 | 7 | 16 | 9 |
| 5 | 8 | 18 | 10 |

Exactly five gaps are permanently absent in the full list. Eventually dₙ = n + 5. Removing the first pair to require x ≥ 1 changes the shift to six when counting from zero.

## 2. The results

**Theorem 1.** Let a family of lists K be finite and closed under reducing any entries, ignoring zero entries and permutations. Every list in that family is ordered if and only if each passes the window test of §4 with its smaller lists. Every ordered list in such a family has the following tail, where h counts missing nonnegative gaps, δ is one if gap zero occurs and zero otherwise, and φ = (1+√5)/2.

```
dₙ = n + h
c  = 1 − δ − 2h
xₙ = floor(φdₙ) + c + εₙ,     εₙ ∈ {−1, 0, 1}
```

**Computer-assisted corollary.** The following three families pass the test. The finite cutoff applies to the smaller variable heap during verification. Each conclusion extends to arbitrarily large pairs.

| Fixed list after deleting zeros | Lists including empty | Finite cutoff | Data |
|---|---:|---:|---|
| Every partition of total at most 21 | 3,506 | 60,000 | [Windows](source/rows.txt) |
| One heap of size at most 61 | 62 | 420,000 | [Single heaps](source/single.txt) |
| At most 128 heaps of size one | 129 | 140,000 | [Unit heaps](source/ones.txt) |

The union has 3,506 + 40 + 107 = 3,653 members. For the first family alone the checker constructs 130,056,266 losing pairs and checks 190,295 permanent omissions across the lists. The infinite conclusion uses an induction on gaps. The counts alone would give no guarantee.

**Theorem 2.** For any finite K whose entries are at most 820, with no limit on their number, each of xₙ − φn, yₙ − φ²n and dₙ − n is bounded as n grows. The constants can depend on the entire list K.

## 3. How to enumerate a list exactly

With every heap except one prescribed, precisely one value of the remaining heap loses. Two such values would be joined by a one-heap move. For existence, induct on the sum of the prescribed heaps. If all are zero the only losing value is zero. Otherwise each nonempty reduction of the prescribed heaps leads to a smaller prescription with one losing last value. The last heap either stays put or decreases by the XOR of the prescribed reductions. This excludes only finitely many starting values. If no last value lost, a sufficiently large value could not reach a loss by changing either the prescribed heaps or just the last heap. It would itself lose.

Symmetry now pairs every nonnegative integer with its unique mate, allowing at most one diagonal pair. At the least unused coordinate x, try gaps d in increasing order. Skip used gaps and previously occupied x+d. Skip a candidate whenever it has a move to a losing pair in a reduced list J. The first survivor is the true mate. The true mate passes all tests. A smaller survivor could not reach a loss within K either. A reduction of x would use a previously paired coordinate, a reduction of x+d would need the true mate of x, and equal reductions would reuse a gap.

For a reduction from K to J with XOR u, reductions i and j on the variable heaps must obey j = i XOR u. The signed gap of the target is

```
d + v,     v = i − (i XOR u) = 2(i AND u) − u.
```

Thus |v| ≤ u. If the sign changes, look up the reversed pair. A single fixed-heap reduction with the other heaps unchanged is a separate move. Every target’s smaller coordinate is at most x, which is why the same cutoff for all the smaller lists suffices.

Choose L a power of two exceeding every u. Once an XOR witness blocks a gap at x, increasing both variable reductions by L preserves their XOR because their high bits agree. Finding such a witness at every x in L consecutive positions excludes that gap forever after. This argument does not use single-heap witnesses.

## 4. The finite window

For a gap d already assigned, write a(d) for its lower endpoint and b(d) = a(d) + d. Process lists in increasing order of fixed total. In each list run the exact enumeration through a last assigned gap F. Seek s and a positive rational η satisfying the following three conditions.

1. F > 2 and 2 ≤ s < F. The final stretch consists of exactly the consecutive gaps s through F. Every earlier pair has gap below s and both endpoints smaller than the corresponding endpoints at s. Also b(s) < a(F).
2. Each missing gap below s has a permanent XOR witness in every residue, available by a(F). Count these gaps as h, set c = 1 − δ − 2h and require −1−η < e(d) < η for s ≤ d ≤ F, where e(d) = a(d) − φd − c.
3. For every fixed-heap reduction to J with XOR u, require F+1−u ≥ sⱼ and the following separation, using the already certified starting gap, offset and tolerance of J.

```
cⱼ − c > 1 + η + ηⱼ + φu.
```

**Why this suffices.** Try d = F+1. The next free coordinate x is at most a(F)+2, since upper endpoints above a(F) are at least two apart. Hence b(s) < x < b(F). Take t with b(t) < x < b(t+1). Exactly d−h lower endpoints and t+1−h upper endpoints lie below x. Subtracting the duplicated diagonal gives x = d+t+c. The integer inequalities on either side of x give

```
−1 − e(t+1)/φ  ≤  x − φd − c  ≤  (−1 − e(t))/φ.       (1)
```

In particular the proposed x stays in the error band. Its proposed upper endpoint exceeds all earlier ones. A blocking target in J would have positive gap at least d−u and lower endpoint greater than φ(d−u)+cⱼ−1−ηⱼ. Separation puts that lower endpoint strictly above x, which is impossible even for a single fixed-heap reduction. All smaller gaps have been used or permanently excluded. So d is accepted, and the same argument repeats indefinitely.

**Why every ordered family eventually passes.** Suppose all lists are ordered. Each has finitely many missing gaps. Equation (1) applies far enough into any ordered tail by the same counting argument. It contracts the distance to the interval [−1,0] by a factor at most 1/φ from the larger of the two earlier distances. The distances are therefore bounded. Taking a limit superior gives zero, since both earlier indices tend to infinity. This proves the three-valued error claim. Away from any fixed neighborhood of integer values of φd, we even have a(d) = floor(φd)+c eventually.

Now let J result from removing one fixed token and put Δ = cⱼ − c. If Δ ≤ 2, choose m in {1,2} of the same parity as Δ. The floor step from φ(d−1) to φd equals m infinitely often, with both fractional parts bounded away from zero and one. This follows from the equidistribution of the multiples of irrational φ modulo one. At late such d,

```
a(d) − aⱼ(d−1) = m − Δ = i,     i even and nonnegative.
```

Removing one fixed token and i, i+1 variable tokens has XOR zero and joins two losses. This contradiction proves Δ ≥ 3. A reduction of M tokens consequently gains at least 3M in offset while u ≤ M. Taking η = 3/16 throughout gives strict separation since 1 + 2η + φ < 3.

Finally, for each missing gap d, attacks from smaller lists are eventually periodic in x by §3. There are finitely many shifts and each has a fixed target if it exists. Single-heap attacks on that gap occur only finitely often. If one residue had no eventual attack, choose arbitrarily late x of that residue with both x and x+d lower endpoints. Such x exist because lower endpoints have relative density 1/φ in each residue. Indeed they differ from the sequence floor(φt)+c on only a density-zero set of indices by (1) and equidistribution. Applying equidistribution to φt/L gives the same density in every residue. Two translates of sets of relative density 1/φ must intersect since 2/φ > 1. At such x the missing gap d would be available before the much larger actual gap. This contradicts the greedy rule. Thus each missing gap has full periodic coverage. Taking sufficiently long final stretches now meets all three conditions.

The criterion recognizes success. On an unordered family a search for a passing window may run forever.

## 5. Why the number of fixed heaps can be unlimited

The key to Theorem 2 is an upper bound on how late a losing gap can appear. We first establish this bound for one fixed heap, then propagate it by induction.

### The residue check for one heap

For 62 ≤ k ≤ 820, consider reductions of the fixed heap k to j from 0 through 61. Choose L as the least power of two exceeding k. For each possible residue i of the first variable reduction, put u = k−j and v = i − (i XOR u). Write f for the fractional part of φd. When the target at gap d+v has its ordinary lower endpoint floor(φ(d+v))+cⱼ, it blocks the following residue of sufficiently large x.

```
x − floor(φd) ≡ i + cⱼ + floor(φv + f)     (mod L)
```

Specifically x ≥ φd+Cₖ suffices for a constant Cₖ, since every target has a bounded offset and only finitely many shifts occur. Equation (1) allows deviations from the ordinary endpoint only arbitrarily close to the breakpoint f = {−φv} for sufficiently large d. Distinct shifts have distinct breakpoints. At each breakpoint discard every witness using that shift, then require the remaining witnesses to cover every residue. These witnesses work on a neighborhood of the breakpoint. Between breakpoints all the floors are constant, so the same checks also cover the intervening intervals.

The [integer sweep](source/cover.cpp) passes through k = 820 over 329,011,328 residue and breakpoint combinations. At 821 it cannot certify residue 363 modulo 1,024 at shift −280. This is a limit of the test, which uses only the first 62 target lists. In the passing range every large gap that occurs must therefore start at

```
x ≤ φd + O(1).                                             (2)
```

### From a deadline to bounded errors

For each K let A(t) and B(t) count lower and upper endpoints strictly below t, respectively. Write D(t) for one plus the largest gap assigned at a start below t, or zero if none. The number of unused gaps below D(t) is H(t) = D(t) − A(t). We prove Theorem 2 together with H(t) = O(1) and D(t) = t/φ + O(1) by induction on the fixed total. The ordered lists through one fixed heap of size 61 supply the initial cases.

With two or more positive fixed heaps, remove one from each of two of them to obtain J. By induction H for J is bounded, so only finitely many gaps can be missing forever. Every sufficiently large gap d occurs in J at a lower coordinate φd + O(1) by the inductive bounds on both endpoints and gap. Any x at least that large could reach that loss by equal additional reductions of the variable heaps. Thus (2) holds for this K too.

When a gap d strictly exceeds D(x), call this a jump. At a jump,

```
d ≤ x/φ + O(1).
```

Indeed any fresh gap at least D(x) has an unused upper endpoint. All gaps above x/φ plus a sufficiently large constant clear every smaller-list attack, by the induction bound for Dⱼ(x+1) and the bounded shift v. The greedy rule takes no larger gap than necessary.

At any cut, at most a bounded number of holes already present can ever fill later. Take the last jump at v before that cut. All holes still present were already open immediately after v and have gaps at most v/φ+O(1). Any large one that later fills must have gap at least v/φ−O(1) by (2). There are boundedly many such integers. Without a jump there are no holes.

Let U and V be the respective maxima of t/φ−A(t) and A(t)−t/φ over integer cuts from zero to T. Only a jump can increase H, and the jump bound gives H(t) ≤ U + O(1). For z = floor(t/φ), at most max(0,D(z)−(t−z)) starts below z can have uppers at least t, by distinctness of gaps. Consequently

```
B(t) ≥ min(A(z), t−z−H(z)) ≥ t/φ² − U − O(1).
```

Since A(t)+B(t) equals t up to the diagonal correction, V ≤ U + O(1). For the converse choose the first w with w+A(w) ≥ t. We have w ≥ (t−V)/φ and A(w) ≤ t−w+1. Any pair starting at or after w and ending below t has gap below t−w ≤ D(w). It fills a hole that was already open at w. Only boundedly many such pairs exist. Thus B(t) ≤ A(w)+O(1), giving U ≤ V/φ+O(1). These inequalities bound U, V and H. Now A(xₙ) = n gives the lower-coordinate estimate. The bound on D gives the upper bound on the gap, while (2) gives the lower bound. Adding the gap to the lower coordinate completes the induction.

## 6. Reproduction and limits

The [source guide](source/README.md) explains the two C++ enumerators, exact arithmetic, data fields, and small independent game-tree comparison. In the source directory run the following with Python 3.10 or later and a C++17 compiler.

```sh
python3 -BS check.py
python3 -BS check.py --full
```

The first command checks the stored summaries, recomputes 67 lists, compares 3,485 positions against the game rules, restores 1,000 withheld entries and runs the residue sweep. The second rebuilds every table. The [enumeration log](source/enumeration.log) records cumulative counts for totals zero through 21. The mathematics above is needed in addition to the programs.

For an example far beyond the search range, use [the gap query](source/query.py) with K = (61) and d = 10⁴⁰. It gives the losing pair

```
x = 16180339887498948482045868343656381176754
y = 26180339887498948482045868343656381176754
```

The algorithm uses x = d+t+c from §4. Equation (1) places t in a fixed-width interval about d/φ. The bracket b(t) < x < b(t+1) becomes a(t) < d+c ≤ a(t+1), so one can find t recursively at progressively smaller gaps. Caching overlapping calls keeps a bounded number of arguments at each depth for a fixed list.

The finite-window characterization, extended families and bounded-displacement argument are the contributions examined here. The cases with one small fixed heap include known results. We have found no matching larger theorem in the cited literature. The work is a computer-assisted preprint with internal checks. In particular, bounding deviations still permits a sequence that swaps adjacent gaps infinitely often. Whether the genuine game can sustain such disorder for any fixed list remains unresolved here.
