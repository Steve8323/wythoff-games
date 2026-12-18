# End-Wythoff on any row has only finitely many exceptions

Fix a positive integer tolerance a and a finite interior row K, and let L and R be the unique left and right extensions that make K a losing row. In each direction the losing gaps between the two endpoint piles run r, r+a, r+2a, … from a seed r, and every other losing pair has gap below r and smaller pile at most H=300(L+R+1).

This is the generalized rule asked about in [Nowakowski, Games of No Chance 6, A5, p. 62](https://library.slmath.org/books/Book71/files/GONC6-04.pdf#page=8). [Fraenkel and Reisner](https://library.slmath.org/books/Book56/files/41fraenkel.pdf) treat ordinary End-Wythoff (a=1), including a general recursive description and a detailed analysis for equal boundary completions. We use their boundary idea and separate the record gaps by direction. The new step is the finite cutoff for the directional exceptions at general tolerance.

## The game

A position is a finite row of heaps. A move reduces one end heap by any positive amount, or reduces both ends by positive amounts k,l with |k−l|<a. A heap reduced to zero disappears and exposes the next heap on that end. With one heap left only a single reduction is available. The last player to move wins. Call a losing position cold.

## A row that reads differently in reverse

Take tolerance 2 with interior (1, 4). The losing extensions are 11 on the left and 1 on the right. If the left endpoint is smaller, the successive record gaps start 1, 3, 5. If the right endpoint is smaller they start 11, 13, 15. One list for both orientations would already fail at the boundary. A record also describes only the difference between the endpoints, so an algorithm still has to locate the smaller endpoint and deal with pairs that set no record.

## Sliding a distant exception down to a free start

Each pile size has exactly one cold mate on each end. So on each axis the record starts on one side and the record upper endpoints on the other side nearly partition the integers. Since record gaps step by a, this forces the starts to have density 1/α and the upper endpoints density 1/β, with error bounded in terms of M=L+R. An exception far out with gap d could then be slid down to a free start t≤H. The slid pair has no move to a cold pair, so it is cold and repeats the gap d, which is impossible.

## Boundary data

For an interior row K there are unique L,R≥0 making (L,K) and (K,R) cold. A zero denotes an absent heap, and L=R=0 precisely when K is cold. The empty interior has completion 0.

Existence follows by induction on the length of K. Vary the left extension of a nonempty K. A cold entry excludes all other cold entries by a single reduction. Suppose no entry were cold. A winning reply could then never reduce only the extension. Reducing the opposite end fixes one of finitely many shorter or smaller rows, each with at most one cold left extension by uniqueness alone. The reduction of the variable heap lies in a finite set, bounded by the opposite end size plus a. This excludes only finitely many starting sizes, a contradiction. The same argument works on the right.

Now put x,y around K and write a cold pair as (x,y), including the axis pairs (0,R) and (L,0). No other axis points are cold. Applying the extension result to (x,K) and (K,y) shows that each coordinate in each role is used exactly once. A positive pair is cold exactly when it has no legal move to one of these pairs, counting moves that remove a whole end.

## Records step by a

In the positive orientation write a cold pair as (s,s+d) with d≥0. In the negative orientation write it as (s+d,s). A diagonal pair counts on both lists. Order each list by increasing start s. The seed gap r is R or L respectively, from the pair with s=0. A record is a gap strictly larger than every earlier gap on its list, with the seed as the first record.

**Lemma.** The records that occur are, in order, r, r+a, r+2a, … . Every other gap on the list is strictly below r, and there are at most r such nonrecords.

*Proof.* Let g be the previous record. A new record is at least g+a, since otherwise both coordinates could be reduced to the previous record pair with reductions differing by less than a.

Suppose the new record exceeded g+a at start s. Test the pair with the same start and gap g+a. No single reduction reaches a cold pair. The start s already has its unique mate farther out, and an earlier pair using the test pair's upper endpoint would have had gap greater than g. A two-end reduction to a pair on the same side has removals differing by at least a, and one to the other side has removals differing by at least g+a. So the test pair would be cold, a contradiction.

For any later nonrecord gap d≥r, choose the largest earlier record g≤d. Then 0≤d−g<a, so both endpoints can be reduced to that record pair. Repeating any gap is likewise impossible. Hence nonrecords have d<r, and there are at most r of them because no gap repeats in a given direction. ∎

That both record lists are infinite follows from the count below.

## Counting records

For each orientation let A(t) be the number of record starts below t and B(t) the number of record upper endpoints below t. Index the record starts as xᵢ from i=0. Set

    α=(2−a+√(a²+4))/2,   β=α+a,   1/α+1/β=1.

For a finite horizon T let E be the maximum of |A(t)−t/α| over both orientations and all integers 0≤t≤T. Whenever xᵢ<T, the identity A(xᵢ)=i gives |xᵢ−αi|≤αE. The matching upper endpoint is xᵢ+r+ai. Hence

    |B(t)−t/β| ≤ αE/β + M/β + 1.

For the upper bound use βi<t+αE. For the lower bound, every i≥0 with βi<t−r−αE actually occurs below t, since then i<t/α−E≤A(t), and its upper endpoint is below t by the same estimate. This avoids assuming in advance that either record sequence is infinite.

On one axis, A on one side plus B on the other differs from t by at most M+1. The missing coordinates belong to nonrecords, with at most one duplicate for a diagonal record. Thus E≤αE/β+M/β+M+2. Since α/β≤(1+√5)/(3+√5)<2/3, uniformly in T,

    |A(t)−t/α| ≤ 9(M+1),     |B(t)−t/β| ≤ 7(M+1).

Both record sequences are therefore infinite. Including nonrecords, the upper-endpoint count in either orientation has discrepancy at most 12(M+1).

## The cutoff

**Theorem.** Every nonrecord has smaller coordinate at most H=300(M+1).

*Proof.* Suppose a nonrecord (s,s+d) has s>H, reversing sides if necessary. For t=1,…,H exclude t if t is an upper endpoint on the left, if t+d is an upper endpoint on the right, or if t is a nonrecord start on the left. By the interval bounds, the two upper-endpoint tests remove at most 2H/β+48(M+1) values in total. The last removes at most M. Since 2/β<4/5, some t survives.

The pair (t,t+d) has no two-end move to a cold pair, because (s,s+d) could make the same move with s−t added to both removals. A single reduction of the left heap would use t+d as a right upper endpoint. A single reduction of the right heap would either use t as a left upper endpoint or give a pair starting at t with a smaller gap, necessarily a nonrecord since d<r. All are excluded, so (t,t+d) is cold. This repeats gap d, a contradiction. ∎

## Computing with the result

For fixed a and K, the algorithm below decides the winner and gives a winning move in time polynomial in the binary lengths of the two endpoint piles.

### A finite prefix

Process s in increasing order on the two lists. Skip s if it is already an upper endpoint on the relevant axis. Otherwise its mate is at least s. Test d=0,…,r−1 in order, rejecting a used upper endpoint or a two-end move to an earlier cold pair. For such d only the axis pairs and earlier nonrecords need checking for two-end moves, since later record gaps are ≥r+a on this side and ≥a on the other. If no test succeeds, take the next record.

A first successful candidate is cold. If its true mate were larger, the candidate would have no cold option. Moves decreasing the smaller coordinate go to points with lower start, and reducing only the larger coordinate would have to hit its unique mate. The same holds for the first candidate on the other side. Equal starts in opposite orientations cannot attack one another, and a diagonal is entered only once in the pair table.

### A distant move

[solve.py](source/solve.py) tabulates starts through H, which finds every nonrecord. On a given axis let C(t) count the coordinates below t in those pairs. Let δ(t)=1 if both seeds are 0 and t>0, otherwise 0. With bars for the opposite orientation,

    A(t)=t+δ(t)−C(t)−B̄(t).

A coordinate on this axis is a record start, an upper endpoint of an opposite record, or part of a nonrecord pair, and only the origin can be a record in both directions. In turn B̄(t) counts the initial stretch of indices j with

    Ā(t−r̄−aj)>j.

This count is within 12(M+1) of t/β, so search that bounded neighborhood. For t>H+1 the seed already counts, so every recursive query has j≥1. The arguments contract to (α/β)t+O_{a,K}(1). With caching, boundedly many distinct integers occur at each depth for fixed a,K, which gives polynomial bit time. Irrational floors are evaluated by integer square root.

To find the mate of x, check the nonrecords, then test whether A(x+1)>A(x). If so the gap is r+aA(x). Otherwise x is the upper endpoint of the opposite record of index B̄(x). A record of known index i is recovered by inverting A near αi with the proved bound. A winning move reduces one endpoint to its mate, or reaches a nonrecord, or reaches a record whose signed gap is within a−1 of the current signed gap. Only two record indices per side need testing.

### Finding L and R

Build the tables bottom-up for contiguous subrows of K. The data for K without its last heap yield L by matching that last heap in the right role. The data for K without its first heap yield R.

## Checks

Run `python3 -BS check.py` from `source/`. The [checks](source/check.py) compare 1,960 small starts and 1,835 winning replies against literal play. Three independent axis sweeps go past H. Distant queries through 10⁵⁰+7 check the mate in both directions and invert the record index. With a=2 and K=(1,4), L=11 and R=1, so the two record lists start at 1 and 11 and advance by two.

```python
from solve import move, table
P = table(2, (1,4))
x = 10**50 + 7
y = P.mate(0, x)
assert move(2, (x,1,4,y)) is None
assert move(2, (x,1,4,y+1)) == (x,1,4,y)
```

## Limits

The polynomial bound holds with a and the interior fixed. The preprocessing depends on the numerical sizes of the intermediate L and R, and no uniform polynomial bound in all the input bits is claimed.
