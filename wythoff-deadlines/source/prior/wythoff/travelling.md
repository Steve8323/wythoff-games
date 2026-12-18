# An exact travelling defect for one artificial predecessor

**Bounded displacements and one fill every two Fibonacci scales are compatible with the local greedy rule.** The following infinite example has one artificial predecessor, an offset margin exactly three, and a prescribed finite boundary. It gives a limitation on local rigidity arguments. It is not a counterexample to Fraenkel’s game. In particular the predecessor and the first 324 pairs are inputs, with no claim that the unrestricted game generates them.

Write φ=(1+√5)/2 and a_i=floor(φi). The artificial predecessor has the pairs

    (a_i−1, a_i−1+i),   i≥1.

These partition the nonnegative integers by Beatty complementarity and have no diagonal. The predecessor could formally be reached by removing a single token from a fixed heap. It has c_parent=−1.

## The exact rule after the boundary

At the least unused coordinate x choose the least nonnegative gap d not yet used such that x+d is unused and (x,x+d) does not hit the predecessor. A hit means either that (x,x+d) itself is a predecessor pair, or that subtracting i and i XOR 1 from these coordinates yields a predecessor pair in either order, for some i≥0. For d≥2 the tests are exactly

* x=a_d−1,
* x−(a_(d−1)−1) is even and nonnegative,
* x−(a_(d+1)−1) is odd and nonnegative.

These follow from i−(i XOR 1) equal to −1 for even i and +1 for odd i. The rule is the normal smaller-prefix test with removal XOR one. No additional blockers arise in this example.

The finite boundary below leaves exactly gaps 4 and 9 missing below 326. They remain blocked forever because a_(d+1)−a_(d−1)=4 for d=4,9, so the last two tests cover both parities at all sufficiently large x, already by x=50. For ranks n starting at zero write i=n+2, and use the baseline

    A_i=a_i−4,   B_i=A_i+i.

The current offset is −4, in agreement with two omitted gaps and one diagonal. The margin is 3.

### The boundary

Prescribe the following eight pairs first in the indicated order.

    (0,8) (1,6) (2,9) (3,4) (5,11) (7,10) (14,16) (19,19)

Then prescribe (A_i,B_i) for 10≤i≤315. For 316≤i≤325 use lower endpoints A_i, and in order the gaps

    317 321 316 322 319 325 320 318 323 324.

This ends the prescribed part. The greedy rule begins at shifted rank 326. In particular the boundary pairs themselves need not pass those greedy tests.

## Theorem

Let j₀=520 and j_(m+1)=j_m+a_(j_m)+2. The greedy tail assigns gap i at every shifted rank i except for the disjoint blocks j=j_m through j+6. At those seven ranks it assigns, in order,

    j+1, j+2, j+3, j+4, j+5, j+6, j.

On the greedy tail all lower endpoints differ from A_i by at most two. Every block contributes exactly one fill. As j_(m+1)=φ²j_m+O(1), the number of fills through lower coordinate T is log(T)/(2 log φ)+O(1). Thus the logarithmic alternative cannot be improved using these local hypotheses alone.

## Proof by local coordinate exchanges

We describe the entire matching, then verify greediness. For a change in a set of upper endpoints, change the lower endpoints in the affected region by exactly the opposite set difference. This ensures every coordinate stays used once. The two tables below make those changes explicit. Individual changes away from the tables follow one simple rule.

### Ordinary single-coordinate changes

A neutral change at index i uses lower A_i+e and gap i, where

* e=+1 is allowed when {φi}>1/φ,
* e=−1 is allowed when {φi}<1/φ.

In each case the new upper B_i+e replaces the baseline upper B_i. The required change in the lower set is a neutral change with sign −e at the following index.

    e=+1    r=a_i+1,    A_r=B_i+1,
    e=−1    r=a_i,      A_r=B_i−1.

Indeed {φ(a_i+1)}=(1−{φi})/φ and {φa_i}=1−{φi}/φ, proving the new sign is admissible. The two floor identities follow at the same time from φ²=φ+1. Thus the change of lower coordinate at r exactly compensates the upper change at i.

The output indices of distinct neutral changes are strictly ordered. The only possible equality would require consecutive a_i differing by one, with the earlier sign positive. That sign forces the step to the next a to equal two. Lower endpoints are also strictly increasing across neighboring neutral changes in this construction. In detail, an adjacent pair of signs +,− could conflict. This cannot occur among the outputs of distinct neutral changes, since a negative input followed by a positive input gives output indices separated by at least two. For a single neutral change next to an unchanged coordinate, a positive sign has a gap of two to its right and a negative sign a gap of two to its left.

### First block

At j=j_m put f={φj} and t=a_j. We always have

    3/8 < f < 2−φ.

This holds directly at 520. At j'=j+t+2 the new phase is 2φ−3+(2−φ)f, which maps the indicated interval into itself.

At indices j through j+6 the following table gives offsets of lower coordinates from A_j, offsets of upper coordinates from B_j, and the assigned gaps minus j.

    index offset        0  1  2  3  4  5  6
    baseline lower      0  1  3  5  6  8 10
    actual lower        1  2  4  5  7  9 10
    gap minus j         1  2  3  4  5  6  0
    baseline upper      0  2  5  8 10 13 16
    actual upper        2  4  7  9 12 15 10

For the first block only, the upper changes in the prescribed boundary generate exactly these lower changes together with neutral changes of sign −1 at j−8, j−7, j−5, j−3, j−2. To check this, the ten baseline upper endpoints of the boundary permutation, relative to A_520, are

    −14 −12 −9 −6 −4 −1 2 4 7 9.

The new ones, sorted relative to the same origin, are

    −13 −11 −8 −5 −3 −1 0 3 6 8.

The first eight prescribed pairs account exactly for the nonnegative coordinates from the baseline pair sets with 0≤i<10. Beatty complementarity after subtracting four proves the baseline coverage.

### Second block

The first table's upper changes are compensated by the lower changes at indices t+1 through t+10 in the next table. Here lower coordinates are relative to B_j, upper coordinates relative to z=B_j+t. All gaps are the indices themselves.

    index minus t       1  2  3  4  5  6  7  8  9 10
    baseline lower      1  3  4  6  7  9 11 12 14 15
    actual lower        0  1  3  5  6  8 11 13 14 16
    baseline upper      2  5  7 10 12 15 18 20 23 25
    actual upper        1  3  6  9 11 14 18 21 23 26

To verify the lower baseline use A_(t+r)−B_j=floor(φr−f/φ). The two positive displacements at r=8,10 have phase greater than 1/φ.

Now A_(j')=z+3. The following lower-coordinate table, relative to z, compensates exactly the upper changes in the second block.

    index minus j'     −1  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14
    baseline lower      1  3  4  6  8  9 11 13 14 16 17 19 21 22 24 26
    actual lower        2  4  5  7  8 10 12 13 15 16 17 19 20 22 24 25

This reproduces the first block at j', together with neutral changes of sign +1 at offsets −1 and 7, and −1 at offsets 11 and 14. All floors and sign tests in the tables hold throughout the displayed phase interval, by substitution at its endpoints with the indicated strict inequalities. This closes the recursion.

### Separation and completeness

Other neutral changes propagate alongside the tables. In the first block their input ranks are ≤j−1 or ≥j+7. Their output ranks are ≤t−1 or ≥t+12, respectively. For the right boundary, the phase at j+7 exceeds 1/φ, so only sign +1 could occur there. In the second block these outer ranks propagate to ≤j'−3 or ≥j'+17. Thus they miss the newly introduced signs and the new first block, with room on either side. At the left boundary of the first block even a positive change at j−1 leaves its coordinate strictly below the first actual coordinate. At the right boundary j+7 can only move up. For the second block there are unchanged buffer ranks t and t+11, whose coordinates relative to B_j are −1 and 17. The initial neutral changes are all negative. This verifies the ordering conditions for every lower coordinate.

For a direct check that generations do not overlap, start with the interval [500,550] containing the first block and its five companions. From a generation interval [l,r] use [a_l−2,a_r+2] for the next one. The two tables, their extra signs and the neutral rule lie in these bounds. For instance the second block generates new ranks as far as j'+14, while a_(t+10)≥j'+13. The bounds after n steps lie between 495φ^n and 554φ^n, by summing the rounding errors as a geometric series. Since 495φ>554 these intervals are disjoint and tend to infinity.

Consequently the changes are locally finite. Every change to the baseline upper multiset is matched by exactly the opposite change to the baseline lower multiset in the next generation. Every coordinate occurs exactly once, with the initial singleton counted once. All actual gaps are distinct and exhaust the nonnegative integers other than 4 and 9.

### Verification of the tail rule

The prescribed starts all precede the greedy tail in size. The starts in the first eight pairs need not be in order relative to the later seed entries. On the greedy tail lower endpoints are strictly increasing and every coordinate is covered, so each scheduled lower endpoint is the least unused coordinate at that step. The proposed upper endpoint is unused. Outside the first blocks the prescribed gap i is the least unused apart from the two permanent holes. At a standard or negative lower displacement the smaller-prefix hits are impossible. At a positive neutral displacement, the previous step a_i−a_(i−1) is one, so even the lowest of the three hit thresholds, a_(i−1)−1, exceeds A_i+1. This also applies to the two positive displacements of the second table.

For the first block only the delayed gap j needs special attention. At the first six lower offsets r=1,2,4,5,7,9, the odd ones hit via the predecessor gap j−1, whose lower offset is 1. The even ones would reuse already taken upper coordinates B_j+2 and B_j+4. Each next fresh gap is larger than its rank by one and has no hit. At r=10 the delayed gap is free. The predecessor thresholds for j−1, j and j+1 are at lower offsets 1,3,4. The two differences 9 and 6 have the wrong parities and 10 differs from 3. Thus the delayed gap is taken and the next ordinary gap resumes. This proves the asserted infinite continuation.

## Replay

Run `python3 -BS travelling.py`. The script checks the finite seed and compares a direct greedy continuation with the recursive prediction through shifted rank 28,000. It finds fills at ranks 526, 1,369, 3,576, 9,354 and 24,481. The argument above, rather than a finite sample, establishes all later blocks.
