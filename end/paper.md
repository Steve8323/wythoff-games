# Generalized End-Wythoff on any finite row

**Abstract.** For every positive integer a and every finite row of heaps, the following algorithm determines the winner and gives a winning move. With a and the interior fixed, its running time is polynomial in the binary lengths of the two endpoint piles. Even for an asymmetric interior, in each direction the losing endpoint gaps eventually advance by exactly a. We give a finite bound for all the exceptions.

This is the generalized rule asked about in [Nowakowski, Games of No Chance 6, A5, p. 62](https://library.slmath.org/books/Book71/files/GONC6-04.pdf#page=8). [Fraenkel and Reisner](https://library.slmath.org/books/Book56/files/41fraenkel.pdf) treat ordinary End-Wythoff (a=1), including a general recursive description and a detailed analysis for equal boundary completions. We use their boundary idea and separate the record gaps by direction. The new step here is the finite cutoff for the directional exceptions at general tolerance.

## Rules and boundary data

Reduce one end heap by any positive amount, or reduce both ends by positive amounts k,l with |k−l|<a. Removed heaps disappear, exposing the next heap on that end. With one heap left only a single reduction is available. The last player to move wins. Call a losing position cold.

For an interior row K define the unique L,R≥0 making (L,K) and (K,R) cold. A zero here denotes an absent heap. L=R=0 precisely when K is cold. Existence follows by induction on the length of K. For example varying the left extension of a nonempty K gives a column of games. A cold entry excludes all other cold entries by a single reduction. If no entry were cold, a winning reply could never reduce only the extension. Reducing the opposite end fixes one of finitely many shorter or smaller rows, each with at most one cold left extension by uniqueness alone. The reduction of the variable heap then belongs to a finite set, bounded by the opposite end size plus a. This excludes only finitely many possible starting sizes, a contradiction. The same argument works on the right and the empty interior has completion 0.

Now put positive x,y around K. Write a cold pair as (x,y), including the axis pairs (0,R) and (L,0). No other points on those axes are cold. Each coordinate in each role is used exactly once, by applying the extension result to (x,K) and (K,y). In particular any positive pair is cold exactly when it has no legal move to one of these pairs. Moves that remove a whole end are included.

## A row that reads differently in reverse

Take tolerance 2 with interior (1, 4). The losing extensions are 11 on the left and 1 on the right. If the left endpoint is smaller, the successive record gaps start 1, 3, 5. If the right endpoint is smaller they start 11, 13, 15. Using one list for both orientations would already fail at the boundary. A record describes the difference between the two endpoints, so an algorithm still has to locate its smaller endpoint and deal with pairs that set no record.

## Record gaps

Treat the orientations separately. In the positive orientation write a pair as (s,s+d) with d≥0. In the negative orientation write it as (s+d,s). Count a diagonal pair on both lists. Order each list by increasing s. Its seed gap r is R or L respectively, from the pair with s=0. A record is a gap strictly larger than every earlier gap on its list, including the seed as the first record.

**Lemma.** The records in order are r,r+a,r+2a,… . Every other gap on the list is strictly below r.

First prove the assertion for the records that occur. With previous record g, a new record must be at least g+a. Otherwise both coordinates could be reduced to the previous record with difference of reductions less than a. Suppose it exceeded g+a at start s. Test instead the pair with the same start and gap g+a. There is no single reduction to a cold pair. Its start already has its unique mate farther out, and any earlier pair using the new upper endpoint would have had gap greater than g. A two-end reduction to a pair on the same side has difference of removals at least a, and a reduction to the other side has difference at least g+a. Thus the test pair itself would be cold, a contradiction. Finally a later nonrecord lying at or between two earlier record gaps is attacked by the smaller record. Repeating an endpoint gap itself is likewise impossible. Hence the only nonrecords have d<r. There are at most r of them since no gap repeats in a given direction. Infinitely many records on each side will follow from the count below.

### Computing a finite prefix

Process s in increasing order on the two lists. If s has already been used on the relevant axis as an upper endpoint, skip it. Otherwise its mate must be at least s. Test d=0,…,r−1 in order, rejecting an already used upper endpoint or a two-end move to an earlier cold pair. For such d only the axis pairs and earlier nonrecords need to be checked for two-end moves, since all subsequent record gaps are ≥r+a on this side and ≥a on the other. If no test succeeds take the next record. A first successful candidate must be cold. If its true mate were larger, the candidate would have no cold option. All moves decreasing the smaller coordinate go to points with lower start, and reducing only the larger coordinate would have to hit its unique mate. The same argument applies to the first candidate on the other side. Equal starts in opposite orientations cannot attack one another, and a diagonal is entered only once in the pair table.

## An explicit cutoff for asymmetric interiors

Put M=L+R. For each orientation use A(t) for the number of record **starts** below t, B(t) for the number of record **upper endpoints** below t, and xᵢ for record starts indexed from i=0. Write

    α=(2−a+√(a²+4))/2,   β=α+a,   1/α+1/β=1.

For a finite horizon T let E be the maximum of |A(t)−t/α| over both orientations and all integer 0≤t≤T. Whenever xᵢ<T, the identity A(xᵢ)=i implies |xᵢ−αi|≤αE. The corresponding upper endpoints are xᵢ+r+ai. Hence

    |B(t)−t/β| ≤ αE/β + M/β + 1.

For the upper bound use βi<t+αE. For the lower bound all i≥0 with βi<t−r−αE actually occur below t, since then i<t/α−E≤A(t). Their upper endpoints are below t by the same estimate. This avoids assuming in advance that either record sequence is infinite.

The count A on one side plus B on the other differs from t by at most M+1. The missing coordinates are nonrecord contributions, with at most one duplicate for a diagonal record. Thus E≤αE/β+M/β+M+2. Since α/β≤(1+√5)/(3+√5)<2/3, we get, uniformly in T,

    |A(t)−t/α| ≤ 9(M+1),     |B(t)−t/β| ≤ 7(M+1).

Both sequences of records are infinite. Including nonrecords gives an upper-endpoint count discrepancy of at most 12(M+1) in either orientation.

**Cutoff.** Every nonrecord has smaller coordinate at most H=300(M+1).

Suppose a later nonrecord (s,s+d) exists, reversing sides if necessary. For t=1,…,H exclude t used as an upper endpoint on the left, t+d used as an upper endpoint on the right, and t used as a nonrecord start on the left. The two upper-endpoint tests eliminate at most 2H/β+48(M+1) possibilities in total by the bounds on intervals. The last eliminates at most M. Since 2/β<4/5, some t survives.

Now (t,t+d) cannot make a two-end move to a cold pair, because (s,s+d) could make the very same move with s−t added to both removals. A single reduction of the left heap would use t+d as a right upper endpoint. A single reduction of the right heap would either use t as a left upper endpoint or yield a pair starting at t with a still smaller gap, necessarily a nonrecord since d<r. Thus (t,t+d) is itself cold. This repeats gap d, a contradiction.

## Computing a distant move

[solve.py](source/solve.py) first tabulates starts through H. All nonrecord pairs are then known. On a given axis let C(t) count the coordinates below t belonging to those pairs. The origin correction δ(t) equals 1 if both seeds are 0 and t>0, otherwise 0. With bars denoting the opposite orientation we have

    A(t)=t+δ(t)−C(t)−B̄(t).

Indeed a coordinate on this axis is either a record start, the upper endpoint of a record on the opposite side, or part of a nonrecord pair. Only the origin can be a record in both directions. In turn B̄(t) counts the initial stretch of indices j satisfying

    Ā(t−r̄−aj)>j.

The count is within 12(M+1) of t/β. Search that bounded neighborhood. For t>H+1 the seed already counts, so every recursive query has j≥1. The arguments contract to (α/β)t+O_{a,K}(1). With caching, only boundedly many distinct integers occur at each depth for a fixed a,K. This gives polynomial bit time. All irrational floors are evaluated by integer square root.

To recover a mate at x, check the nonrecords, then whether A(x+1)>A(x). If so the gap is r+aA(x). Otherwise x is the upper endpoint of the opposite record of index B̄(x). Conversely recover a record of known index i by inverting A near αi, using the proved bound. A winning move can reduce one endpoint to its mate, or reach one of the nonrecords, or reach a record of signed gap within a−1 of the current signed gap. Only two record indices per side need testing.

To compute L and R for an arbitrary input, build these tables bottom-up for contiguous subrows of K. The data for K without its last heap yield L by matching that last heap in the right role. The analogous data without the first heap yield R. This completes the recursion on the length of the row. The preprocessing depends on the numerical sizes of intermediate L and R. No uniform polynomial bound in all the input bits is claimed.

## Replay

Run `python3 -BS check.py` from `source/`. The [checks](source/check.py) compare 1,960 small starts and 1,835 winning replies against literal play. Three independent axis sweeps go past H. Distant queries through 10⁵⁰+7 check the mate in both directions and invert the record index. For instance with a=2 and K=(1,4), L=11 and R=1, so the two record lists start at 1 and 11 respectively and advance by two.

```python
from solve import move, table
P = table(2, (1,4))
x = 10**50 + 7
y = P.mate(0, x)
assert move(2, (x,1,4,y)) is None
assert move(2, (x,1,4,y+1)) == (x,1,4,y)
```
