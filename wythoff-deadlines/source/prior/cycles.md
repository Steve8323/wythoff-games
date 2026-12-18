# Restrictions on repeating Wythoff defects

**A first failing prefix must obey the following gap theorem.**

    Either Q(T) = (1/2) log_φ T + O(1)
    or liminf Q(T) / log_φ T ≥ 1.

Here Q counts returns to skipped gaps by lower coordinate. If the
lower limit is finite and strictly below one, there must be an
immediate predecessor of offset margin exactly three. At equality
1/2 there is exactly one jump and one fill every other band. Their
indices form a single two-band chain. The lower starts have a
prescribed Beatty profile up to the return, and the actual predecessor
moves give a direct arithmetic test of that return. The coefficient R of the squared logarithm
in the lower-coordinate error count must then be a positive integer.
It determines the return delay exactly, as shown in Section 8.

More generally the profile classification holds for every repetition
with no two consecutive jumping bands, allowing several chains.

The argument concerns case 2 of the [finite repetition theorem](wythoff/periodicity.md)
for the normal-play XOR game, assuming every smaller prefix is ordered.
It does not eliminate that case in full. In particular it leaves
repetitions with consecutive jumping bands and the faster-growth
alternative open. All claims below are for sufficiently late bands.

## Notation and conclusion

Use the clean bands and shifted rank i of that theorem. Write

    a_i = floor(φi),  b_i = a_i+i,  A_i = a_i+c,  B_i = b_i+c,
    x_i = lower coordinate,  d_i = gap,  y_i = x_i+d_i,
    z_i = upper coordinate in sorted order,  f_i = {φi}.

Here φ is the golden ratio and c=1−δ−2h uses the diagonal flag and
the number of permanently omitted gaps. In each band [s,a_s) the
gaps permute the band. They equal i except in bounded neighborhoods
of jumps. A jump is an assignment strictly beyond the first fresh
gap, and a fill is an assignment below the previous maximum. A band
is active if it contains a jump, equivalently a fill.

The first two sections apply to arbitrary finite repetitions. For
the more precise classification in Sections 3–6, assume the repetition
has rate 1/2, or assume that it has no consecutive active bands,
including at the period boundary. We prove the following conclusions.

1. The active bands are exactly every other band. Each has the same
   positive number q of jumps. There is at most one temporary hole
   at a time, so Q(T)=(q/2) log_φ T + O(1).
2. The jump indices form q chains, each satisfying

       j' = b_j+2,          f_j → 2−φ.

   On each chain, the phase approaches the limit from one fixed side.
   For every jump, x_j=A_j+1. At least one immediate predecessor J
   has c_J−c=3. In particular c=min_J c_J−3, with the minimum over
   one-token reductions. This fixes the candidate diagonal parity.
3. For some fixed k≥6 on each chain, at ranks j through j+k,

       x_(j+r) = A_j+1+a_r                       (0≤r≤k),
       d_(j+r) = j+r+1                          (0≤r<k),
       d_(j+k) = j.

   The return offset u=1+a_k is the first even integer ≥10 of the
   form 1+a_r with a_r−a_(r−1)=1 that passes the predecessor tests
   below. The first possible offsets are 10, 18, 26, 34. In
   particular there is a test for the whole profile, not just a
   seven-rank trial.

## 1. Two bounds from sorted endpoints

In band t let G_t be the maximum number of temporary holes. In
shifted indices the number just after rank i is
max_{r≤i} d_r − i, so G_t=max(d_i−i) on that band. Define

    U_t = max_i (x_i−φi−c)_+,
    L_t = max_i (φi+c−1−x_i)_+.

These are precisely the largest positive and negative lower mark
strengths, taking zero for an absent sign. They are bounded by
the finite repetition theorem. For G=G_t we have

    x_(i−G)+i ≤ z_i ≤ x_i+i+G.                              (1)

For the right inequality count all pairs through rank i. For the
left, every earlier rank r<i−G has d_r<i. Exactly i minus the band
start many band gaps are <i. Among the remaining ranks at most G
can have such a gap. Any remaining endpoint with d_r≥i is at least
x_(i−G)+i, proving the bound by counting. Within G of the start
the left bound also follows from the ideal guard and gap
permutation. One can instead omit the guard ranks altogether,
since their upper marks vanish.

Reflecting sorted upper marks into the next lower band divides
strength by φ and reverses sign. Thus (1) gives

    U_(t+1) ≤ L_t/φ + G_t,
    L_(t+1) ≤ (U_t + G_t)/φ.

Iterate twice and then sum. On any late band t,

    U_t ≤ G_(t−1) + Σ_(k≥1) φ^(−2k) [G_(t−2k)+G_(t−2k−1)] + o(1).
                                                                  (2)

Here the G's are read periodically backwards. The error is
exponentially small by boundedness of the initial U. The G's are
periodic because each nonzero change of gap is copied together
with its signed size.

A jump attaining G_t≥1, at i, had to skip the fresh gap
i+G_t−1. Its upper endpoint is beyond all previous ones.
A predecessor reached by removing M≥1 fixed tokens changes
the gap by at most M and its offset is at least c+3M. Its lower
coordinate is at least

    φ(i+G_t−1−M)+c+3M−1−o(1).

This uses the ordered predecessor tails and includes a move leaving
the pair unchanged. Hence

    U_t ≥ φG_t−2/φ−o(1)            on any active band.       (3)

## 2. Activity costs and a universal lower bound

**Every active band needs U_t≥1/φ−o(1).** To prove this, consider
any subsequence of active bands with U_t≤1/φ+o(1). By (3) each has
G_t=1. At every jump j the only temporary hole is the new gap j,
and the fresh gaps are used successively until j is filled. We have

    2−φ−o(1) ≤ x_j−φj−c ≤ 1/φ+o(1).

Therefore x_j=A_j+1 and 2−φ−o(1)≤f_j≤1/φ+o(1).
The predecessor bound just used excludes M≥2 and any one-token
margin larger than three. Only a one-token predecessor of margin
three, at gap j−1, can reach the skipped candidate. Its lower
coordinate must be A_j+1, since the lower bound is strictly above
A_j. The hit has variable removals zero and one.

For this predecessor the lower coordinate at gap j+1 is A_j+4
or A_j+5 by the same phase bounds and the ordered-tail error.
It must be A_j+4. To see why, all odd positive offsets from A_j
are already blocked at gap j by the j−1 target. A j+1 target of
offset 5 would block every even offset ≥6 by XOR one.
Offset 2 reuses the jump's upper endpoint B_j+2. Moreover
x_(j+1)=A_j+2, by strict increase and

    x_(j+1) ≤ A_j + f_j + φ + 1/φ + o(1) < A_j+3.

Thus gap j+2 is assigned there, since the temporary count cannot
rise above one. Its upper endpoint B_j+4 excludes offset 4.
The gap could never return, contrary to the band permutation.

The j+1 target of offset 4 now gives f_j≤2−φ+o(1), so

    f_j→2−φ,          x_j−φj−c→1/φ.                         (4)

This proves the lower bound on U_t, since it excludes any
subsequence below 1/φ by a fixed positive amount.

### The minimum of a periodic walk

Let g be the mean of G_t over its period. Suppose g≤α for a
positive number α. In the doubly infinite periodic extension we
can select an active phase t such that

    Σ_(d=1)^j G_(t−d) ≤ α j      for every integer j≥1.     (5)

Indeed take the running sum with increments G_t−α and select a
point no higher than any earlier value. Such a point occurs in
every period by taking a minimum over one period and using
nonpositive drift. If the next increment comes from an inactive
band, advance to the first active one, preserving the condition.
Use arbitrarily late repetitions of this phase.

For α=1/2, (5) implies G_(t−1)=0 and a total at most k over the
first k brackets of (2), by taking j=2k+1 and using integrality.
Thus U_t≤1/φ+o(1). Indeed the weights φ^(−2k) are strictly
decreasing, and multiplying the partial-sum bounds by successive
weight differences and summing gives Σ_(k≥1) φ^(−2k)=1/φ.
If any partial-sum bound were strict, the resulting upper bound
would be smaller by a fixed positive amount. This contradicts
the activity cost. In particular g<1/2 is impossible, since then
the partial-sum bounds are strict for large k.

The mean number of fills per band is at least g. Every temporary
hole present must be filled before the band ends. In case 2 this
mean is the coefficient of log_φ T in Q(T). Case 3 has infinite
lower limit, proving the stated lower bound for a first failure.

### Larger predecessor margins force more returns

Write D = min_J(c_J−c)−3≥0, over one-token predecessors. Then

    g ≥ ceil(φD−2),      and g≥1 if D≥1.

In fact each reduction chain includes a first step with margin ≥3+D.
Thus the right side of (3) increases by D. Choose α=g in (5),
selecting t at a period minimum. At this phase the next increment
is nonnegative, so G_t≥ceil(g). The coefficients in (2) are
nonincreasing in the lag and sum to 1+2/φ=√5. By the same
partial-sum argument, U_t≤√5 g+o(1). Hence

    φ ceil(g) − 2/φ + D ≤ √5 g.

In particular g≥φD−2. If g is an integer this gives the claimed
rounding. Otherwise set N=ceil(g). Each partial sum in (5) is at
most Nj−1. Partial summation now gives U_t≤√5 N−1+o(1), since
the first weight is one. Thus

    N ≥ φD−2+φ,          g>N−1≥φD−2+1/φ.

More precisely N≥ceil(φD−2)+1, since φ>1. This proves the
rounding also in the nonintegral case. For D=1 the nonintegral
bound gives N≥2, excluding g<1. For larger D the rounded
inequality suffices. For example, a minimum immediate margin of
seven forces a mean of at least five fills per band.

### Equality and alternation

If g=1/2, choose the phase t from (5) with α=1/2. Each bracket
in (2) equals one. We have U_t→1/φ and (4) supplies a sharp
one-token predecessor J. We claim G_(t−2)=1.

If G_(t−2)=0, (2) applied two bands earlier gives
U_(t−2)≤1+1/φ+o(1)=φ+o(1), since G_(t−3)=1.
The direct recurrence

    U_t ≤ G_(t−1) + (U_(t−2)+G_(t−2))/φ²

forces U_(t−2)→φ. At a maximizing rank i we then have
x_i=A_i+2 and f_i→2−φ. Strict increase and the upper bound
U_(t−2)≤φ+o(1) force x_(i+1)=A_i+3, because
f_i+2φ→2+φ<4. Such an i is away from the ideal guards.
But the predecessor J has its lower entry at gap i exactly
A_i+3, since the phase stays away from a rounding boundary.
The ordinary assignment i+1 at rank i+1 would move there by
removing one fixed token and one from the upper heap. This
contradicts inactivity.

Thus G_(t−2)=1 and G_(t−3)=0. The same argument applies at t−2
because the remaining brackets all equal one, and it repeats
backwards. The bands alternate.

Finally, if we assume separation directly with no rate condition,
take the maximum G over all band phases. On every active band
(2) gives U_t≤G/φ+o(1), as each bracket is at most G and
G_(t−1)=0. At a band attaining G, (3) implies G≤2/φ, hence G=1.
Separation now gives g≤1/2, forcing the equality case just proved.

## 3. Exact jump ancestry

Consider a jump j' in an active band. Its positive lower mark at
cut x_(j') has strength tending to 1/φ. Reflect twice backwards.
The intervening band has gaps equal to ranks and its sorted upper
list is x_i+i, so this step simply subtracts the intervening index
from the cut. We obtain a positive sorted upper mark at some rank i
in the preceding active band, with cut T satisfying

    j'=T−c,       T−φ²i−c → φ.

Indeed if the intervening upper index is v=x_(j')−c−j',
the previous cut is T=x_(j')−v. By (1) and U≤1/φ+o(1) on active bands,
the integer T must equal x_i+i+1 and x_i−φi−c→1/φ.
Moreover d_i=i+1. Otherwise all upper endpoints through rank i
would be <T. The rank i is at bounded distance from its block's
jump j. Both f_i and f_j tend to 2−φ. Irrationality of φ excludes
any nonzero bounded difference, so i=j eventually. This proves
j'=b_j+2.

Every jump has such a parent, with at most one child per parent.
The active-band jump counts are periodic and nonincreasing, hence
constant. There are exactly q chains. Two jumps in the same
active band become arbitrarily far apart by the same irrationality
argument. On each chain

    f_(j') = 2φ−3+(2−φ)f_j

at all late steps. The fixed point is 2−φ, which no positive
integer index attains. The side of approach is constant. Each
jump has exactly one fill, giving the claimed formula for Q.

## 4. Exact predecessor tests

For any nonempty removal from the fixed heaps write J for the
resulting prefix, w for the XOR of removals and Δ=c_J−c. A target
at gap j+v has lower coordinate A_j+H_v where, for every v≠1,

    H_v = Δ + 2 + a_(v−1).

This follows from (4), irrationality at the limiting phase for
v≠1, and the ordered predecessor error tending to the interval
[−1,0]. Allow negative subscripts in a_r=floor(φr). For v=1,
H_1 is eventually constant on each chain, either Δ+1 or Δ+2.
One may use both possibilities for a conservative exclusion test.

To justify constancy, write d=j+1, d'=j'+1. On an ordered
predecessor tail a unit error below the ideal at d travels to a
unit error above the ideal at a_d. A unit error above travels to a
unit error below at a_d+1. This follows by reflecting the single
ordinary mark. For instance the positive cut a_d+c_J+1 shifts by d
and reflects at rank a_d+1. All late errors are at most one in
magnitude. If f_j tends to 2−φ from above, f_d tends to zero, so
the only possible error is negative. Two steps send it to
a_(a_d+1)=a_d+d+1 when starting with a positive error, or to
a_(a_d)+1=a_d+d when starting with a negative error. In the
from-above case a_d=a_j+2 and the latter is d'. In the from-below
case f_d tends to one, a_d=a_j+1 and only the former is possible,
again giving d'. Thus any late error along this chain persists,
which proves eventual constancy.

At offset u the test for the delayed gap j is the following.

* If the removal changes only one fixed heap, equality u=H_0
  excludes the gap by a single-heap move.
* For every submask m of w put v=2m−w. Set i=u−H_v. If i≥0 and
  (i AND w)=m, the XOR removal of i and i XOR w reaches this
  predecessor, excluding the gap.

These are exactly the [signed-gap tests](background/theorem.md)
on sufficiently large ranks. The special one-token blocker from
Section 2 excludes every odd positive u.

## 5. Why the pre-return profile is forced

We show that the two-band update is triangular in the coordinate
offset u at the first jump. Fix a chain and work on any bounded
range around it. Other jumps are eventually absent there.

At jump j put t=a_j and z=B_j+t. Write Y for the offsets, relative
to B_j, of upper endpoints from ranks j,j+1,… . Let V_1,V_2,… be
the increasing nonnegative integers outside Y. Locally the next
band has

    x_t=B_j−1,       x_(t+s)=B_j+V_s    (s≥1).

Indeed all earlier upper entries are <B_j−1. For the immediate
previous one, a_j−a_(j−1)=2 and x_(j−1)≤A_(j−1)+1.
Earlier ranks have d_i≤i+1 and smaller starts. No endpoint
from rank j onwards is below B_j. Counting at B_j−1 and taking
the complement gives the formulas.

The intermediate gaps are ordinary. Its upper endpoints from t
onward are z−1 and z+V_s+s. At rank j'−2=t+j the following
lower list therefore starts at z, by counting, and uses exactly
the offsets outside

    Z={V_s+s : s≥1}.

As Y begins with 2,4 and has no other element below 6, V starts
with 0,1,3,5. Thus Z begins 1,3,6,9. Since A_(j')=z+3,
the next jump's possible lower offsets are exactly

    {u≥1 : u+3 is outside Z}.                               (6)

These are local statements about any fixed bounded range on a
sufficiently late chain. In particular they never require a
global complement extending through unrelated later defects.

Before a return at offset u the scheduled fresh gap at the
r-th lower entry is j+r+1, starting with r=0. Thus Y contains
that entry's offset plus r+1. At a return the offset itself
enters Y. A retained gap j cannot be blocked by any prior upper
before the jump, and its own earlier upper collisions are precisely
membership in the already generated part of Y.

For u≥4, deciding (6) only uses membership of offsets strictly
below u in the previous Y. In fact V_s+s=u+3 requires s≥4
because the first three values of Z are 1,3,6. Hence V_s≤u−1.
Offset u=3 is already ruled out
by 6∈Z. Offsets 1 and 2 occur. Thus iteration forces the
pre-return profile one offset at a time. More explicitly,
assume all smaller lower offsets and return decisions have
stabilized with no return so far. All smaller Y memberships
have stabilized as well, since an upper offset cannot precede
its lower offset. Equation (6) fixes the next lower membership,
and the earlier Y together with Section 4 fixes its eligibility.

There is an explicit fixed point of the same triangular test if
one always postpones the return. Take lower offsets 1+a_r for
r≥0. Then

    Y = {2+b_r : r≥0},
    V_1=0,  V_2=1,  V_(r+2)=2+a_r    (r≥1),
    Z = {1,3} ∪ {4+b_r : r≥1}.

Beatty complementarity gives exactly the original offsets in (6).
By the induction they apply through the first permitted return.
Such a return exists because actual delays are uniformly bounded
and every jump has a fill. For u=1+a_r≥4 avoidance of 2+b_s
is equivalent to a_r−1 being an a-value, or a_r−a_(r−1)=1.
The upper coincidences at 2,4 and the odd-offset blocker leave
10 as the first possibility. This proves the claimed rule.

## 6. Consequences for exclusions

Each of the following is sufficient to exclude every nontrivial
repetition with separated active bands.

* No candidate offset min_J c_J−3 is compatible with the actual
  diagonal flag or the already certified permanent holes.
* Some one-token predecessor has even Δ≤12. Then H_(−1)=Δ−2
  is even and at most ten. The XOR-one move excludes every even
  u≥10.
* Removing one token each from two distinct fixed heaps produces
  Δ≤10. Its XOR is zero, so H_0=Δ excludes every u≥10.
* Such a two-heap removal has Δ≤18 and any other test independent
  of the exceptional v=1 rounding already blocks u=10. The next
  eligible offset cannot precede 18.

The margin and test are necessary conditions only. Passing them
does not establish that the finite seed of the actual game can
reach the profile. The [artificial recurrence](wythoff/travelling.md)
takes u=10 and shows why this distinction matters.

## 7. A gap above the minimum rate

**The finite logarithmic coefficient is either 1/2 or at least 1.**
In particular Sections 3–6 classify every nontrivial repetition
of rate below one, even if adjacency of active bands is allowed
at the outset.

Here are the details. Suppose the rate is less than one. Use the
period minimum in Section 2 with α=g<1. At the selected active
phase t we have G_(t−1)=0 and U_t≤2/φ+o(1), since the first
k brackets of (2) have sum ≤2k. Thus G_t=1 by (3). Fix a sharp
one-token predecessor, whose existence was proved in Section 2.
Write J_i for its lower coordinate at gap i and E_i=x_i−φi−c.
Set γ=2−φ=φ^(−2).

### Two local obstructions

First, every inactive band has U≤1+o(1). The predecessor steps
J_(i+1)−J_i are eventually one or two, by the ordered bracket.
If x_i≥J_i−1, strict increase gives x_(i+1)≥J_i. Equality is
forbidden at ordinary gap i+1 by the removal of one fixed token
and one from the upper heap. Thus x_(i+1)≥J_(i+1)−1. This would
propagate to the ideal end guard, where x_i=A_i≤J_i−2. It follows
that throughout the inactive band x_i≤J_i−2≤φi+c+1+o(1).
Consequently L_t≤1/φ+o(1).

Second, at a reset with no temporary hole, there is no jump at i
if both E_i and E_(i+1) are at most γ+o(1). Indeed (3)'s pointwise
blocker estimate forces E_i→γ, a unit jump, and a sharp predecessor
target at gap i−1 of offset 1 at A_i. Now f_i→1/φ. The target at
gap i+1 has offset 5 because the phase is away from a discontinuity.
We have x_(i+1)=A_i+2 by the bound on E_(i+1), so the skipped
gap i cannot be taken there. The next fresh gap i+2 cannot be
blocked at so small an E_(i+1), by the same pointwise estimate
for a second temporary hole. Thus i+2 is assigned, and the
odd-offset, even-offset and upper-collision argument of Section 2
prevents i from ever returning. This local obstruction holds
regardless of what happens farther to the right.

### Propagation of the leftmost jump

Start with the first jump j of band t. The rank satisfies

    γ−o(1) ≤ E_j ≤ 2/φ+o(1),      x_j=A_j+1 or A_j+2.

At i<j in this band, E_i<1. Otherwise x_i=A_i+2 and
f_i≥2−2/φ−o(1)>0.7. The sharp predecessor has J_(i−1)=A_i+2
there, which excludes ordinary gap i by XOR one. The phase at i−1
is uniformly away from a rounding boundary. We also have
−1−E_i≤1/φ+o(1) for i<j by the preceding inactive band.

The following step uses just these bounds on j and the preceding
prefix, so we will be able to iterate it. At the reset j, gap j+1
is necessarily available by (3)'s pointwise estimate, as a second
hole would require E_j≥2−o(1). Write

    T=x_j+j+1,       s=x_j+1−c,        j*=T−c.

Then z_j=T. All prior upper endpoints are smaller than T−1.
Every later start is larger than x_j and every later gap is at
least j. Equality to T would repeat a used endpoint.

In the next band, denote the coordinates by a superscript +.
We have x⁺_s=T−1. Indeed T−1 is free of upper endpoints and
the count of upper ranks below it stops just before j. For all
r<s the positive lower strengths are at most γ+o(1). Any such
positive mark comes from a negative upper mark at some i<j,
where z_i=x_i+i and the lower negative strength was at most
1/φ+o(1). For i≥j, z_i≥T+(i−j) puts any reflected negative
upper mark at rank ≥s+1. Also E⁺_s<0 by reflection of the
positive mark at T. The second local obstruction therefore
prevents a first jump anywhere before s. At s itself an
ordinary gap is automatic by the target bound. Consequently
z⁺_s=T−1+s and later upper entries exceed this by at least two.

In the second following band, counting at the free coordinate
T+s now gives x⁺⁺_(j*)=T+s and

    E⁺⁺_(j*) = (E_j+1)/φ².

This is between 0.52 and 0.86 on all sufficiently late steps.
In particular x⁺⁺_(j*)=A_(j*)+1 and the phase is between
0.14 and 0.48. If no earlier jump occurs, the sharp target
J_(j*−1)=A_(j*)+1 forces a jump here.

We check the possible earlier jumps carefully. A positive lower
mark at r<j* in the second following band comes from a negative
upper mark at an index l<s in the intervening band. Indeed
z⁺_s=T−1+s and the later z⁺ increase strictly. Since all these
earlier l were ordinary, the mark comes from an original positive
upper mark at cut P=r+c<T, and its strength has been divided
by φ². For original i<j the original strength is <1. For i>j
we have B_i≥T. This last inequality uses B_(j+1)≥B_j+2,
and if T=B_j+3 then f_j>0.7 so B_(j+1)=B_j+3.
At i=j only P=T−1 could have strength exceeding one. Therefore
all positive strengths before j*−1 are ≤γ+o(1), and at j*−1
they are at most 2/φ³+o(1)<0.48. The second local obstruction
still excludes a first jump at j*−2, because any jump there
would force phase tending to 1/φ and hence the same next start
A_(j*−2)+2 even with the relaxed bound 0.48. Thus the first
jump is at j*−1 or j*.

For use at the next step, negative lower strengths before j*
are at most γ/φ+o(1). Indeed they are reflected from positive
upper marks at l<s, where the gaps are ordinary and the
positive strengths were ≤γ+o(1). An upper positive mark at
l≥s cannot contribute, since B_s≥T+s and B increases by at
least two. We have proved the required prefix bounds again.

The new first jump therefore has x=A+1 and E between
γ−o(1) and 0.86. On repeating the argument, the possible
exception at j*−1 disappears. The mark at P=T−1 then has
strength at most 0.86 before two divisions by φ, so even
this rank cannot jump. The new first jump must be exactly
j*=b_j+2. Induction gives a permanent chain in every other
band, with f_j→γ as in Section 3. The intervening band has
no jump through s=a_j+2. All of these inductions concern the
already bounded actual tail. The o(1) tolerances above come
from the ordered predecessors and fixed inequalities with
slack. The inherited negative bound improves to γ/φ+o(1)
after one step and the positive prefix bound improves to
γ+o(1), so no errors accumulate under iteration.

### Stabilization around the chain

We do not yet know whether additional jumps occur close to
this chain. We prove that within any fixed distance, the full
local play stabilizes on successive two-band steps. In the
intervening band use center t=a_j, reusing the notation of
Section 5.

First, all predecessor tests at fixed offsets stabilize.
For the first band this was proved in Section 4. In the
intervening band the needed floors follow from

    a_(t+v)=b_j+floor(φv−f_j/φ).

Only v=2 has an integral phase limit. For d=t+2 the next
corresponding index is d'=j+2t+5, since a_(b_j+2)=j+2t+3.
If f_j approaches γ from above, f_d approaches one and
d'=b_d+1. From below f_d approaches zero and d'=b_d.
These are exactly the two error propagation formulas in
Section 4. Thus the exceptional rounding stabilizes here too.

Use Section 5's Y and V for the first band. Just as there,
x_t=B_j−1 in the intervening band. The previous rank j−1
has ordinary gap and x_(j−1)≤A_j−1. All earlier upper
endpoints are still smaller. No gap from rank j onward is
below j. The smallest Y member is 2 and 3 is absent. Indeed
the fresh gaps after j are at least j+2, and offset 3 cannot
fill j by the sharp one-token parity test. Thus the first three
V's are 0,1,3. The intervening ranks through t+2 are ordinary
by the prefix proof. Rank t+3 has start B_j+3 and baseline
B_j+4, so it too is ordinary. All later gaps are at least t+4.

The complement calculation of Section 5 now works with

    Z={V_s + d_(t+s)−t : s≥1}

using the actual intervening gaps. Its first three entries are
1,3,6, and the remaining entries are ≥V_s+4. To decide whether
offset u≥4 at the next jump is a lower entry, we test u+3 in Z.
This needs only V's at most u−1 and intervening gap assignments
there. These are determined by Y below u, by greedy play from
the reset at t and by the stabilized predecessor tests. In
turn Y below u needs only lower entries and assignments below u
in the first band. This uses d_i≥j for i≥j in the first band.
The lower offsets 1,2,3 have fixed membership by the first
three entries of Z, since V_4≥4. Hence induction on u gives
eventual stabilization of all fixed positive offsets, including
each associated gap choice, in both bands. Each test is finite
by the uniform bounded displacements. Earlier ranks cannot
introduce a hidden upper collision, since the reset places all
previous gaps below the new ranks and all previous starts below
the new starts.

### Separating any additional groups

By [Section 6 of the finite repetition theorem](wythoff/periodicity.md),
on each phase of a common even period every jump index is
βφ^l+O(1) in band l, for a fixed coefficient β for that label.
Indeed the linear recurrence has roots φ^P and (−1/φ)^P,
and the constant forcing adds only a constant. The same
statement holds for fills. The first jump chain and its
intervening centers have one common coefficient β_0.
There are no smaller coefficients, by the prefix proof.

If other coefficients occur choose b strictly between β_0 and
the smallest larger one. Consider only the suffix of each band
starting at

    r_l=floor(bφ^l)−C

for a sufficiently large fixed integer C. This cut stays inside
the band because its endpoints also grow with fixed leading
coefficients by the bounded rounding recurrence. There are no
jumps or nonordinary gaps within any fixed distance of it on
the late tail. The suffix starts at a reset, and its gaps
permute the suffix.

The proof of the lower bound 1/2 applies to these suffixes.
For precision, the local sorting estimate (1) holds on the
suffix with its own G_l, because earlier starts and gaps are
strictly smaller. A reflected mark of a suffix lower rank
in band l+1 comes from a rank i with |j−φi| bounded by a
uniform constant. Since r_(l+1)−φr_l≥(φ−1)C−1, taking C
large makes i lie in the earlier suffix with enough room for
(1). Only the upper inequalities for U,L are needed, not
surjectivity between the suffixes. The maxima G_l of the
suffixes are periodic, since all gap exceptions are at bounded
distance from jumps and the recorded sizes repeat by phase.
The local activity cost also applies, since the end guards
are unchanged. Thus the same periodic-walk argument gives
at least half a fill per band on average outside the chain.
Together with the chain's own fills this contradicts rate
strictly below one.

All jumps therefore have coefficient β_0 and are within one
fixed distance of the chain or its intervening centers. By
local stabilization their total fill count in every two
successive bands is eventually constant. It is positive and
less than two, so is exactly one. This proves the gap theorem.

## 8. The lower-coordinate error determines the minimum-rate profile

There is an additional quantization. Use E(m) from the finite
repetition theorem for the count of wrong lower entries compared
to A at shifted ranks. Write

    E(m)=R (log_φ m)² + O(log m).

At rate 1/2, R must be a positive integer. It determines the
packet's delay k in ranks and return offset u in coordinates by

    k=ceil(2R φ²),         u=2 ceil(R φ³).

For the separated profiles with q chains, the coefficients obtained
from the individual chains add, so R is an integer at least q.

To see this, consider one of the packets from Section 5 and put
h'=floor(k/φ), m'=h'+1. On its ranks j+i, 0≤i≤k, the errors

    e_i = x_(j+i)−A_(j+i) = 1−floor(f_j+f_i)

are zero or one. For each fixed i≥2 in this packet,
e_i=a_i−a_(i−1)−1 for all sufficiently late packets. Indeed the
step is two precisely for f_i<1/φ, and f_j tends to 2−φ.
Only i=1 can be at the limiting breakpoint.

The possible upper offsets from B_j are 2+b_i for i<k and
1+a_k at the return. As a_k−a_(k−1)=1 we have f_k≥1/φ,
with strict inequality since k≥6. Hence

    b_(h')=floor(φk−φ² f_k)=a_k−2.

The delayed upper therefore sorts at index m' within the packet,
counting from zero. Sorting cannot cross the packet ends since
the starts increase and the gaps permute these ranks. Before m'
the sorted upper errors are 1+e_i. At m' the error is
a_k−b_(m')+e_(m')=0. Thereafter each is

    2+b_(i−1)−b_i−(1−e_i) = −1.

The sum of signed upper errors equals the sum of signed lower
errors by the gap permutation. Thus the difference of the sums
of absolute errors is exactly 2(k−m'). Ordinary slots contribute
zero. By the mark count in Section 5 of the finite repetition
theorem, the increment is averaged over two bands and then
summed over bands, giving R=(k−m')/2 for one chain.

Finally u=1+a_k=1+k+h' is even, so k−m' is even. It equals
floor(k/φ²), and a_k−a_(k−1)=1 precisely when this floor
increases at k. Consequently k=ceil(2R φ²). Substitution gives
u=2(k−R)=2 ceil(R φ³), as asserted.
