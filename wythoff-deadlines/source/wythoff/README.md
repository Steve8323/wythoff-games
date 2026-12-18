# Ruling out the two recurrence cases

Consider the [normal-play XOR game of Fraenkel, §4.3](https://library.slmath.org/books/Book70/files/1002.pdf#page=16). A move reduces one heap, or removes a nonzero vector of nonnegative amounts with XOR zero. Fix a finite prefix K and vary two more heaps. Keep every losing pair (x,y), x≤y, including the finitely many with x below the largest fixed heap. Sort by x from rank zero. Write d=y−x. The question here is whether eventually every next gap is exactly one larger. This uses the reindexing discussed for three heaps by [Sun and Zeilberger, §3](https://sites.math.rutgers.edu/~zeilberg/mamarim/mamarimPDF/wythoff.pdf#page=6).

A skipped gap may be missing forever, or may be filled by a later pair. Count these returns at x<T by Q(T). A first failure of the conjecture has every strictly smaller fixed prefix ordered. The [earlier recurrence theorem](../prior/wythoff/periodicity.md) left a repeating logarithmic case and a faster case. The new argument excludes **both at once** under explicit inequalities.

## The criterion

For an ordered predecessor J, let c_J=1−δ_J−2h_J where δ_J records a diagonal pair and h_J counts permanently missing gaps. Let p be the minimum offset after removing one fixed token. Let δ₀ record a diagonal already found for K, and count only demonstrably permanent missing gaps in h₀. Use

    D₀ = p−1+δ₀+2h₀,
    B = min_{i≠j} c_(K−e_i−e_j) − p.

The second expression uses two distinct positive fixed heaps. Removing one from each has zero XOR, so a losing pair must start strictly before the corresponding losing pair of that gap in the reduced prefix, for all large gaps. Thus B sets a deadline for a return. If another argument proves the same deadline it can also be used, including when the displayed minimum is empty.

Assume all smaller prefixes are ordered. Either row suffices for eventual order, with no restriction on the number or sizes of fixed heaps beyond these hypotheses.

| Certified D₀ | Sufficient deadline |
|---:|---:|
| ≥3 | B≤7 |
| ≥4 | B≤15 |

1. [Deadline proof](deadline.md). A large deviation forces enough earlier slow growth that an old hole could not return by its deadline. Equation (7) also gives stronger tests for some larger margins.
2. [Margin three](tiles.md). Under the short deadline at most one temporary hole can survive at a time. Four rounds of a finite check exclude every recurring nonordinary block by requiring the lower and sorted upper lists to fit each other. [Checker](tiles.py).
3. [Single-hole theorem](origin.md), [two-hole estimates](two.md) and [margin-four suffix argument](four.md). These justify the longer deadline at the larger margin.
4. [Growth and isolation](fast.md). A separate theorem at actual minimum margin D=3 and bounded displacement gives order, or Q(T)=(q/2)log_φ T+O(1) with a positive integer q, or Q(T)=Ω((log T)²). In the last case with zero lower density, infinitely many chains are required and all but finitely many have the same delay. Bounded displacement follows with at least two positive fixed heaps and ordered predecessors. This theorem makes no short-deadline assumption.

The unrestricted conjecture would need to cover prefixes outside these bounds. In particular there is no derivation here that every first failure has D≥3 in the positive-lower-density case, no universal upper bound of 15 on B, and no automatic two-heap deadline for a single positive fixed heap. The [artificial example](../prior/wythoff/travelling.md) is outside the genuine initial conditions.

## The computation for total 21

Fixed prefixes are identified up to permutation and deletion of zeros. The [previous tables](../prior/README.md) give 2,714 ordered prefixes through total 20, including the empty prefix. Those certificates identify every predecessor offset needed here.

* Run the [exact greedy code](../prior/background/exact.cpp) with arguments `21 21 21 2000` to obtain [early.txt](early.txt). The 2,000 bound is on the smaller coordinate in the finite calculation. Each row gives the fixed heaps, largest gap, provisional c, provisional margin, number of retired holes, last missing gap, window start, tolerance numerator in sixteenths and status. The provisional c includes live holes. Its parity still determines whether the diagonal occurred. Only retired holes count toward h₀. Retirement requires a whole period of already available XOR witnesses.
* [apply.py](apply.py) confirms the predecessor and target partition sets exhaustively. Of 792 new prefixes, 741 satisfy (7) with D₀≥4, using G=2 in the bound. Only five of these 741 had passed the earlier window test by that same cutoff. Another 16 pass the margin-three test. This leaves 35.
* Independently of the margin-three check, [extend.cpp](extend.cpp) takes [all 51 outside the first 741](residual.txt) through x=40,000 with their entire downward closure. [All 989 rows](late.txt) pass the [window theorem](../prior/background/theorem.md). These include all 35 remaining cases and cross-check the 16 additional successes.

Thus all 3,506 fixed prefixes of total at most 21 have eventual unit gaps, with **no bound on either of the two variable heaps**. The proof of this count needs the initial general deadline estimate, its one-hole prerequisite, and the older offset and finite-window arguments. It does not depend on the stronger two-hole bound, the chain classification, or the finite packet calculation.
