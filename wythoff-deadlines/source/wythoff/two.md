# Two open holes require a margin below five

**Theorem.** Assume bounded displacements in the normal XOR game,
all strict predecessors ordered, and a minimum one-token offset
margin at least five. If at most two temporary holes are ever
simultaneously open after some rank, the gap sequence is eventually
ordered. There is no density hypothesis and no bound on the lengths
of the fixed heaps.

Use the [one-hole result and conventions](origin.md). In particular,
the shifted ranks start at h, the finite number of permanently
omitted gaps. The lower coordinate is x_i, its centered error is
E_i=x_i−φi−c, and z_i is the sorted upper coordinate at rank i.
An upper mark at cut T reflects into a lower mark at T of opposite
sign at rank T−c−i, dividing strength by φ. The maximum positive
strengths at a lower and an upper rank are respectively

    (E_i)_+,       (z_i−φ²i−c)_+,

and the negative strengths are

    (−1−E_i)_+,    (φ²i+c−1−z_i)_+.

All proof steps concern the sufficiently late tail. Bounded
displacements ensure every temporary hole has bounded age, since
both its creation and its assignment are at ranks within a bounded
distance of that gap. Only the actual behavior of assigned gaps
is needed, not a separate certificate of the permanent omissions.

## 1. Global bounds

The number of temporary holes just after rank i is
max_(r≤i) d_r−i. Thus d_i≤i+2 and

    x_(i−2)+i ≤ z_i ≤ x_i+i+2.

Indeed every rank before i−2 has gap below i. Exactly two other
gaps below i are available after those ranks, since the permanent
holes are already below i. Thus at most i−h upper entries are
strictly below x_(i−2)+i. The right inequality counts through i.

Let U,L be the limsups of the positive and negative lower strengths.
Reflection gives

    U ≤ 2+L/φ,      L ≤ (U+2)/φ,      U ≤ 2√5,     L ≤ 4.

Call a maximal consecutive run of assignments d_i=i+2 a full
run. At its first rank r the gap r+1 was fresh and had to be
blocked. Every assignment reaching two temporary holes from
less than two is such a first rank. A minimum margin D gives

    E_r ≥ D−1−o(1).

Indeed a move removing M≥1 fixed tokens changes the gap by at
most M, and the target offset is at least c+D+3(M−1).
Use the ordered lower endpoint at a gap at least r+1−M.
Only a single token could give equality to the displayed bound.

If D≥6 there are no late full runs since 2√5<5. So assume D=5.
The next sections will show there are only finitely many full
runs in this case as well. The remaining one-hole tail is
ordered by [the one-hole obstruction](origin.md).

## 2. Witnesses for a full run

Put

    P=1+2φ,   N=φ(P−2)=2+φ,   H=φN=1+3φ.

Numerically these are about 4.236, 3.618 and 5.854.
A positive witness for a full run starting at r is the larger
of E_r and E_(r+1), located at the earlier rank in a tie. We
need the following precise asymptotic statement.

* Every sequence of runs of length at least two has positive
  witnesses ≥P−o(1).
* Every sequence of runs containing an index l with
  z_l−φ²l−c≥H−o(1) has positive witnesses ≥P−o(1).

Here and below a statement of the form ≥P−o(1) means a lower
limit at least P. We address how to choose a fixed threshold
for counting in Section 4.

Suppose instead along a subsequence both entries are ≤P−ε
for fixed ε>0. Set d=r+1 and A=floor(φd)+c. The skipped
candidate d has

    4−φ−o(1) ≤ x_r−φd−c ≤ 1+φ−ε.

Thus x_r=A+3 and γ+ε≤{φd}≤1/φ+o(1), with γ=2−φ.
Only a one-token reduction of margin five to gap d−1 can
block. In fact a removal of at least two tokens costs at
least another 3−φ in the lower bound, and a larger immediate
margin costs at least one. The blocking target has lower
entry A+3, and the same predecessor's entry at gap d+1 is
A+7 by the ordered phase bounds.

At a later return to gap d, these two targets exclude the
odd offsets from A starting at 3 and the even ones from 8.
The jump itself uses upper offset 4 from A+d. The next
start must be A+4. Indeed A+5 or more would have
E_(r+1)≥5−1/φ−o(1)>P. If d+2 were assigned at r+1 it
would use upper offset 6, completing the exclusion of d.
Gap d cannot be assigned there because of offset 4. Hence
r+1 fills an older hole, with gap at most r. The run has
length one, and its sorted upper satisfies

    z_r ≤ x_r+r+1.

For this last bound use all ranks before r, with gaps ≤r+1
and starts ≤x_r−1, and the older hole just filled at
x_r+1. Therefore z_r−φ²r−c≤2√5+1+o(1)<H. This proves
both assertions.

## 3. A parent and a strictly later supplier

A positive witness of strength ≥P−o(1) reflects backwards
to an upper negative mark at some index i of strength
≥φP−o(1). Consequently

    z_i < x_(i−1)+i,

because otherwise its negative strength would be at most
L+φ+o(1)≤4+φ+o(1)<φP. Write s=i−2. To reach the requisite
number of entries ≤z_i, there must be at least two ranks
after s whose upper entries are ≤z_i. They must have gaps
<i. All ranks before s have gaps <i already. As exactly
i−h assigned gaps are below i, these two account for all
that remain. In particular d_s=i, and both outstanding
smaller gaps are filled at ranks after s with upper entries
≤z_i.

Thus s lies in a full run called the parent. From
z_i≥x_s+i we obtain

    −1−E_s ≥ φP−2φ−o(1) = N−o(1).

This is the negative witness of the parent. It occurs
strictly after the parent's positive witness. Indeed it
cannot be the first rank r of the run, since E_r≥4−o(1).
If s=r+1 the earlier E_r is larger. The parent has length
at least two and consequently has its own positive witness
of strength ≥P−o(1).

Reflect the negative witness at s backwards once more.
This gives a positive upper mark of strength ≥H−o(1) at
some l in the preceding generation. Such a mark implies
d_l=l+2. Otherwise, all upper entries through rank l are
at most x_l+l+1, using d_v≤v+2 at earlier ranks v<l.
This would give strength at most 2√5+1+o(1). Thus l is
in a full run and by Section 2 that run also has a positive
witness ≥P−o(1).

We need an ordering fact about **any** negative upper mark
arising from a large positive witness and followed, in the
same upper list, by such a high positive upper mark. If
the negative mark is at i, the high positive one at l>i
must belong to a strictly later full run than the run
containing i−2. In fact if l were in the same run then
the two smaller gaps identified above were filled at
ranks later than l, since all the intervening assignments
are full. Their upper entries are ≤z_i. All entries through
rank l−2 are ≤x_(l−2)+l. Counting the two additional
entries gives

    z_l ≤ max(z_i, x_(l−2)+l).

The second quantity has positive strength at most
U−2φ+o(1)<H at rank l, and the first is smaller than z_l.
This is impossible.

## 4. Counting with a fixed threshold

Here is a uniform version that avoids assigning an asymptotic
predicate to an individual run. Choose a fixed sufficiently
small ε>0 and call a run marked if its positive witness is
≥P−ε. For example ε=1/100 suffices. The backward argument
for a marked run uses

    φ(P−ε)>4+φ,        N−φε>0,        H−φ²ε>2√5+1.

It therefore locates a negative witness in its parent, as
above. The parent has length at least two and hence is
marked when sufficiently late. Also every run containing
a positive upper mark of strength ≥H−φ²ε is marked on
the late tail. To verify this directly, the proof of
Section 2 with the chosen fixed ε shows that an unmarked
run must have length one and upper strength at most
2√5+1+o(1). All ordering arguments in Section 3 hold at
these relaxed thresholds.

Call a full run productive if it is a parent of some marked
run. All sufficiently late productive runs are marked.
Opposite signs preserve strict order under reflection. For
a positive upper mark at i and a negative one at l>i,
the cuts differ by at least z_l+1−z_i>l−i. In the opposite
order use B_l+1−B_i>l−i. Subtracting ranks preserves the
order, and bijectivity gives the same fact backwards.

Consider a productive run in the current generation. Its
positive witness comes from a negative upper mark in the
previous generation, locating the productive parent. Its
later negative witness comes from a later positive upper
mark. The ordering fact in Section 3 therefore requires
a **strictly later marked run** than its parent in that
previous generation. Moreover if a marked run follows
the current productive one, its positive witness reflects
to a still later negative upper mark. Its parent must
be strictly later than the first productive parent. To
check the last implication, the negative upper mark at i'
must have i' greater than the intervening high mark l.
If i'−2 were in the first parent run, that run would end
at l−1 at the latest. Then i'=l+1 and i'−2=l−1. But
adjacent full ranks l−1 and l must be in the same run,
contradicting the location of the high mark. This proves
the strict ordering.

For counting, a generation can be chosen purely by scale.
Each parent or supplying run above has first index equal
to the relevant source index divided by φ, up to a bounded
additive error. This follows by reflection and the bounded
ages, since every full run ends at a fill and at least one
hole present at its start remains open throughout the run.
Let C(X) count productive runs with first index ≤X, globally.
The strict ordering gives an injection of these runs into
their productive parents, except for bounded initial terms.
Thus C(X)≤C(X/φ+C_0)+C_0 for a fixed C_0, giving O(log X)
by iteration. Every marked run is within bounded distance
of φ times the first index of a productive parent. Hence
there are also only O(log X) marked runs through X.

Choose α in [1,φ) so that for all sufficiently large n
there is no marked run starting within a fixed large
distance R of α φ^n. Indeed the total length of excluded
intervals of α for n≥n_0 is O(Σ_(n≥n_0) n R φ^(−n)),
which can be made smaller than φ−1. Choose R larger than
all the preceding bounded errors, with a fixed factor
to cover multiplication by φ. In the consecutive scales
[α φ^n, α φ^(n+1)) parents and suppliers of runs in scale
n then lie in scale n−1.

Let C_n count productive runs in scale n. Their distinct
productive parents give C_n≤C_(n−1). If equality holds
at a positive value, the last productive parent in scale
n−1 is used and a strictly later marked run is required
there. Applying the same order argument to that additional
run gives C_(n−2)>C_(n−1). Thus C_n eventually vanishes.
There are only finitely many marked runs.

## 5. Removing the remaining one-step runs

A remaining full run is a singleton. At its start r we
still have E_r≥4−o(1). Its backward upper mark has
negative strength ≥4φ−o(1)>4+φ. As in Section 3 it
requires d_(i−2)=i and −1−E_(i−2)≥2φ−o(1). In particular
i−2 is not the first rank of its full run, so that run
has length at least two and is marked. This is impossible
sufficiently late. The one-hole theorem now proves order.

The argument leaves minimum margin four with two temporary
holes open, and larger numbers of simultaneously open
temporary holes, unresolved.

## 6. A stronger deadline at margin four

**Corollary.** Assume bounded displacements, ordered strict
predecessors, D=4 and at most two open temporary holes on the
late tail. Suppose U≥3φ−1 and that for all sufficiently large
assigned gaps d the start x satisfies the integer deadline

    x ≤ φd+c+3+B+o(1).

Then **B≥16**. In particular, combining this with the
[smaller-U proof](four.md) gives eventual order at D=4 with
at most two holes and B≤15. The high-U argument below uses
only the counting, reflection and jump estimates of Section 1,
and the deadline hypothesis itself. It does not use the
smaller-U proof or any conclusion of [the general deadline
test](deadline.md).

Choose arbitrarily late i with

    z_i = φ²i+c−1−φU+o(1).

Since φU≥2φ+3>φ+4≥φ+L, we have z_i<x_(i−1)+i.
As in the count at the start of Section 3, among the first
i−h+1 upper endpoints at least one comes from a gap ≥i.
Only s=i−2 can supply it, because d_v≤v+2 and starts at
v≥i−1 are too large. Therefore d_s=i, and

    E_s ≤ 2φ−1−φU+o(1) ≤ −4+o(1).

Let j be the start of the full run containing s. Its two holes
remain open through s. The smaller one d satisfies d≤j and
is filled at some r>s. Put

    w=s−j,    q=x_s−x_j−w,    t=x_r−x_j.

These are integers with q≥0. Since E_j≥3−o(1), we have

    w/φ = E_j−E_s+q ≥ 7+q−o(1),
    w+q+1 ≤ t ≤ B+3−E_j−φ(j−d)+o(1) ≤ B−φ(j−d)+o(1).

Suppose B≤15. We obtain w≥12, q≤1, and q=1 requires
w=13 and t=15. Also d≥j−1. If d=j−1, then t=13,
w=12 and q=0. Thus x_(j+a)=x_j+a for 0≤a≤12, and
the return upper x_r+d=x_j+j+12 duplicates the upper at
j+5. If d=j and t=14 we again have q=0 and x_r+d
duplicates the upper at j+6.

This leaves d=j with t=13 or 15. For t=13, w=12 and q=0,
giving E_j≤12/φ−4+o(1). For t=15 the deadline gives
E_j≤3+o(1). In both cases

    3−o(1) ≤ E_j ≤ 12/φ−4+o(1) < 3.42.

Write A=floor(φj)+c and f={φj}. Either x_j=A+3 with
f=o(1), or x_j=A+4 with f>0.58. In the first case
floor(φ(j+1))+c=A+1, in the second it is A+2. In both
cases the phase at j+1 stays away from zero and one.
Thus any ordered predecessor of margin four has lower
coordinate exactly x_j+2 at gap j+1, by its ordered
phase bound. The alleged return to gap j can reach this
predecessor by removing a=t−2 and a−1 from the two
variable heaps, and one token from the relevant fixed heap.
Indeed a is odd, so a XOR (a−1)=1. This contradicts the
return being losing and proves the bound.
