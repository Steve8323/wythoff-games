# The first forced chain at margin three

**A single jump in any sufficiently late isolated interval forces a
permanent two-generation chain on its left.** This holds at the sharp
minimum immediate margin of three. There is no bound on the number
of other jumps in the interval or on the logarithmic rate. The proof
uses an earlier event than the first jump and does not assume a
preceding inactive generation.

Use the normal-play XOR game and conventions of the
[earlier work](../prior/cycles.md).
Assume the strict predecessor slices are ordered. Suppose the current
slice has bounded displacements and liminf Q(T)/T=0. These conditions
include every logarithmically repeating first failure, and the
boundedness is automatic for two or more positive fixed heaps by
[the bounded-displacement argument, §6](../prior/dense.md).
We still need the density condition. We have not proved either that
a failing slice exists or that all slices are ordered.

## Statement and setup

Write a_i=floor(φi), b_i=a_i+i, f_i={φi}, γ=2−φ=1/φ².
Use the shifted index i=n+h separately in each slice, where n is
the zero-based rank by lower coordinate and h is the number of
permanently omitted gaps. Let c=1−δ−2h where δ is the diagonal flag.

    A_i=a_i+c,    B_i=b_i+c,
    x_i=A_i+e_i,  E_i=x_i−φi−c,
    d_i=i+g_i,    y_i=x_i+d_i.

Here x_i is the lower coordinate, d_i the gap, and y_i the upper
coordinate. Write z_i for the sorted upper list. A jump skips one
or more fresh gaps, a fill uses a gap below a previous maximum.
An ordinary rank assigns d_i=i with no temporary holes outstanding.

By the cited bounded-displacement result, h is finite, the permanent
omissions are covered by smaller-prefix moves, and all one-token
predecessors have c_J−c≥3. **Assume at least one has equality.**
Let J_i denote its lower coordinate at eventual gap i. In particular

    J_i = φi+c+3+error,      dist(error,[−1,0]) → 0.

We use separator cuts L<R with no strong rank within a sufficiently
large fixed distance W of either cut. Strength and the choice of W
are detailed below. The successive generations of the interval
[L,R) use the images of both cuts under a, iteratively. They need
not cover the whole band of scales.

Suppose [L,R) contains a jump. Then there is a generation at most
five steps later with a first jump j that continues forever. For
each subsequent two-generation step, the next first jump is

    j' = b_j+2,      f_j → γ,       x_j=A_j+1,      d_j=j+1.

The side of the phase limit is fixed. Within that interval all ranks
i<j are ordinary, with E_i<1 and −1−E_i≤1/φ+o(1). The intervening
generation is ordinary from its left cut through a_j+3, and for all
sufficiently late steps its lower entries at a_j through a_j+3 are

    B_j−1, B_j, B_j+1, B_j+3.

A consequence independent of any later profile analysis is that
every such isolated interval containing a jump must support
infinitely many descendants. Sections 4 and 7 of the
[rate proof](../prior/cycles.md)
give stabilization of predecessor tests and local play around
this chain at every fixed radius. Their local arguments after
finding the chain require only bounded displacements.

## Marks, separators and local rules

A lower mark at i is an integer cut T with
min(x_i,A_i)<T≤max(x_i,A_i). Call it positive when x_i>A_i,
negative otherwise. Its strength is |T−φi−c|. The maximum
strengths of the two signs at i are (E_i)_+ and (−1−E_i)_+.
Use z_i,B_i and φ²i+c for upper marks. A rank is strong if a
lower mark there has strength greater than φ^(−5).

The two lists of coordinates are complementary except for the
one possible diagonal, counted twice. At large T the same total
counts hold for the two ideal lists. Reflecting the intervals
between the ideal and actual counts pairs an upper mark at
(i,T) with an opposite lower mark at

    r=T−c−i,       φr+c−T=(T−φ²i−c)/φ.

Thus strength drops by a factor φ. At an ordinary rank with
z_i=x_i+i, taking a lower mark to the upper list adds i to its
cut without changing strength or sign.

Use K as in [the strong-rank bounds, §§3 and 6](../prior/dense.md),
enlarged to bound all displacements, the ages of temporary holes,
and the distances from nonordinary ranks to jumps. Every jump is
at a strong rank. Every strong output rank is within 20K of a(k)
for some strong input k, and every reflected pair has |r−φi|≤3K.
Take W=1000K. The images of the cuts again have no strong rank
within W, since (W+20K+1)/φ<W. Sufficiently late separators exist
by the density assumption and the cited bounds.

Each interval therefore starts and ends at a reset, with no
temporary holes and a long ordinary guard. The preceding gaps are
all smaller than its first rank, apart from the usual description
of permanently omitted gaps. Its gaps permute the interval.
All counts, reflections and sorting below are global. A mark
reflected into the new interval from outside its predecessor
is within 4K of a guard and weak. Similarly an exceptional
event in the proof is farther than W from both cuts, so the
indices it generates within bounded distance of its image lie
strictly inside the next interval. In using maxima for an earlier
prefix one can always include the adjacent 5K guard sites. They
are ordinary with strengths ≤φ^(−5).

At a reset, a fresh gap i+m with m≥0 can only be blocked if

    E_i ≥ γ+φm−o(1).                                        (1)

Indeed the upper endpoint is free. Removing M≥1 fixed tokens
changes the signed gap by at most M, and adds at least 3M to c
along the reduction chain. The target's lower coordinate is at
least φ(i+m−M)+c+3M−1−o(1). This includes a single fixed-heap
move leaving the pair unchanged. The same inequality applies
to any fresh gap above an outstanding hole.

We will use a local obstruction from the rate proof. Suppose
there is a reset at i, E_i≤γ+o(1) and E_(i+1)≤0.48. Then i
cannot jump. Otherwise (1) forces E_i→γ, x_i=A_i+1 and
f_i→1/φ. Only a one-token predecessor of margin three at gap
i−1 can block, at lower coordinate A_i+1. Its gap i+1 has
lower coordinate A_i+5. Hence all odd positive offsets from
A_i at the skipped gap i are blocked by XOR one via the former
target and all even offsets ≥6 via the latter. By (1), i+1
is assigned at i. Strict increase and 1/φ+φ+0.48<3 force
x_(i+1)=A_i+2. This would reuse B_i+2 if gap i were taken.
Thus i+2 is assigned there by (1), using B_i+4. Both remaining
return offsets 2 and 4 have now been excluded. The interval
permutation forbids such a skipped gap.

## An earlier event and a guaranteed upper mark

In an interval with a jump choose the first rank i at which either
a jump occurs **or e_i≥2**. Call this the event. Before i the
ranks are ordinary with E<1. It is strong by (1) or the size of e.
This definition also works in an interval containing only the
second kind of event. At i itself (1) gives E_i≥γ−o(1)
in the jump case and E_i>1 otherwise.

Define

    m = 2 if f_i≤0.75,  and 3 otherwise,
    T = B_i+m,     s=T−c−i=a_i+m,      q=T−c=b_i+m.

We claim

    z_(i−1)<T−1,     z_i≥T,       B_(i+1)≥T.                (2)

For the first inequality x_(i−1)≤A_(i−1)+1≤A_i and the
prefix is ordinary. In the m=2 case a jump gives x_i≥A_i+1
and d_i≥i+1, or x_i≥A_i+2 already. All later starts are
strictly larger and all later gaps at least i. For m=3, (1)
ensures x_i≥A_i+2 whether or not i jumps. If equality holds,
J_(i−1)=A_i+2 since f_i>0.75 keeps the predecessor phase away
from either rounding boundary. Thus ordinary gap i is forbidden
by removing one fixed token and one from the upper coordinate.
All later starts are at least A_i+3. This proves the second
inequality. The last one follows from the floor step of two
when f_i>0.75, and the general step of at least one.

In the following generation (superscript +), (2) gives

    x⁺_s=T−1,       E⁺_s<0.

Indeed the upper count below T−1 stops just before i, and T−1
itself is free. The rank also follows by reflecting the mark at
T. Any **negative** lower mark strictly before s comes from an
upper positive mark at a cut P. If its original rank l<i, the
strength before division is <1. At l=i one needs P<T, giving
strength ≤m−1−f_i. At l>i the lower bound B_l≥T+2(l−i−1)
gives P≥T+2(l−i)−1, so P−c−l≥s. Thus the possible negative
strength before s is bounded by 1/φ except possibly at s−1
in the m=3 case, where it is at most 1.25/φ.

We now give the two-step argument. This slight endpoint exception
will be handled explicitly.

## Passing to the first jump

There are two ways to ensure the following generation has no
event strictly before s.

* If it already has none, proceed.
* Otherwise restart with its first event, strictly before s.
  The **negative** strengths of the prefix before this new
  event are at most 1/φ. Indeed even the possible exception
  at s−1 cannot be in this prefix.

For the second case use the following observation. If the
current pre-event negative strengths are ≤1/φ+o(1), then the
next generation has no event strictly before its s. To prove
this, every positive lower mark before s comes from a negative
upper mark at some l<i. At l≥i, (2) and strict order give
z_l≥T+l−i, so the reflected rank is at least s+1.
At l<i the input is ordinary and hence the output positive
strengths are ≤γ+o(1). No e≥2 is possible. There is no
first jump there by the local obstruction, including at s−1
since E⁺_s is negative. This proves the observation.

Consequently, after at most one restart, we have (2) with **all**
ranks through s of the intervening generation ordinary. For s itself
use (1) and E⁺_s<0. Before s the intervening positive strengths
are <1 since there was no event there. In particular

    z⁺_s=T−1+s,         z⁺_(s+1)≥z⁺_s+2.

At the second inequality both starts and available gaps exceed
their values at s. Counting the free coordinate T+s now gives

    x⁺⁺_q=T+s,      E⁺⁺_q=(m−f_i)/φ² ∈ (0.47,0.86).

In particular x⁺⁺_q=A_q+1 and f_q lies between 0.14 and 0.53.
If no earlier jump occurs, J_(q−1)=A_q+1 forces one here.

A positive lower mark before q in this second following generation
comes from a negative upper mark at l<s in the intervening one,
since z⁺_s=T−1+s and later z⁺ increase strictly. On this prefix
the intervening ordinary gaps allow a second reflection back to
an original positive upper mark, of cut P and strength divided
twice. Its final rank is P−c, so P<T. For original ranks <i,
the original strength is <1. For ranks >i, B_(i+1)≥T precludes
such a mark. At i only P=T−1 can have strength greater than
one. Consequently positive strengths before q−1 are ≤γ
and those at q−1 are at most 1.25/φ²<0.48. The local obstruction
precludes any first jump before q−1.

Negative strengths before q are at most 1/φ. They reflect
intervening positive upper marks at l<s, where ordinary gaps
and no earlier event give strength <1. Indices l≥s cannot
contribute since B_s≥T+s and B increases by at least two.

We have proved that the first jump j in this new interval
is at q−1 or q. In either case

    x_j=A_j+1,   γ−o(1)≤E_j<0.86,   d_j=j+1.

The lower bound and the unit size follow from (1). Prior ranks
are ordinary, with positive strengths <1 and negative strengths
≤1/φ+o(1). Thus j is itself the next event.

## Indefinite continuation

For this new j, f_j≤1/φ+o(1)<0.75, so we use m=2.
The pre-event negative bound and the observation above ensure
no intervening event through s. The preceding argument repeats
with no restart. Now the only prior exceptional strength at
q−1 is at most (1−f_j)/φ²<0.86/φ²<γ, which excludes a jump
there by (1). The first jump is exactly q=b_j+2, with all
prefix bounds renewed. This proves the induction. The errors
denoted o(1) use the ordered predecessor tails and strict
inequalities with fixed slack, with no accumulation of errors.

The phase map f↦2φ−3+(2−φ)f has fixed point γ and contraction
ratio γ. Its fixed point is impossible at a positive integer
rank. Thus the phase stays on one side and converges. At most
one restart and two successive two-generation steps were needed.

Finally put t=a_j. For the eventual first jumps, f_j is close to
γ, so A_j−A_(j−1)=2 and x_(j−1)≤A_j−1. All earlier uppers
are below B_j−1 and the first one in the packet is B_j+2.
The upper offset 3 from B_j is impossible. Fresh gaps after j
are at least j+2, and a return to j at lower offset 3 is forbidden
by XOR one via J_(j−1)=A_j+1. Taking the complement now gives
the four asserted lower entries. The intervening ranks through
t+2 are already ordinary and the entry at t+3 is one below its
baseline, forcing its gap to be ordinary as well.

## Limits

The assumptions here do not require the repeated regime, a bound
on the number of jumps per band, or vanishing upper Banach density.
They do require bounded displacements, a zero lower density of fills
and the sharp one-token margin. They give a forced chain, not a
proof that actual initial positions can enter it. In particular
a smaller-prefix exclusion of all admissible chain returns would
rule out the entire sharp case under these hypotheses once the
local profile through the return is established.

# A two-generation obstruction at larger margins

**If the minimum one-token margin is at least four, every unordered
tail under the same bounded-displacement and lower-density assumptions
must have two or more temporary holes open simultaneously, infinitely
often.** In particular this rules out all repetitions of disjoint
single-hole packets at these margins, even with arbitrarily many
packets per band or jumps in all bands.

Here there is no sharp predecessor assumption. Use successive
full bands cut at L,a_L,a_(a_L),… with the same weak guards.
Suppose that at most one temporary hole is ever open on the late
tail. In each band a jump j skips j. Until its return, gaps equal
their ranks plus one. The fill at j+k takes j. Call the whole
interval [j,j+k] a packet. Packets are disjoint and lie inside
the bands. All gaps off the packets are ordinary.

## Bounds and the two signs

Let U,L' denote the limiting superior over bands of the largest
positive and negative lower strengths, respectively. Both are
finite by hypothesis. At each late sorted upper index i,

    x_(i−1)+i ≤ z_i ≤ x_i+i+1.

All shifted ranks before i−1 use gaps <i. At most one
further gap <i remains, since permanent holes have been removed
in the shift. All other upper endpoints from rank i−1 onward
are at least x_(i−1)+i. This proves the left bound by counting.
The right one follows from d_r≤r+1. Thus reflection gives

    U ≤ 1+L'/φ,       L' ≤ (U+1)/φ,       U ≤ √5,    L' ≤ 2.

If the minimum immediate margin is at least five, (1) improves
by two, so a jump would require E_j≥2+γ−o(1)>√5+o(1).
It suffices to consider minimum margin four. Fix a predecessor
of that margin. The fresh-candidate inequality (1) now improves
by one, since every removal chain begins with such an extra
unit of margin.

Every jump j has a **positive witness** at j or j+1 with
E≥φ−o(1). Choose the larger E and break ties to the left.
Indeed if E_j≤φ−ε infinitely often, then on this subsequence

    x_j=A_j+2,    γ+ε≤f_j≤1/φ+o(1).

Only a one-token predecessor of margin four at gap j−1 can
explain the jump, with lower entry A_j+2. Its entry at gap
j+1 is A_j+6. Consequently even offsets and odd offsets ≥7
from A_j are blocked at the skipped gap. The jump uses B_j+3.
If x_(j+1)=A_j+3 the next assignment must use j+2 and hence
B_j+5. There would be no possible return. Therefore
x_(j+1)≥A_j+4 and E_(j+1)≥4−φ−1/φ−o(1)>φ. This proves
the witness claim. The witness lies inside its own packet.

Sort the upper endpoints within a packet. The delayed endpoint
inserts at some index m with j<m≤j+k. It cannot precede that
of j since its start is larger and it cannot tie. The identities
and bounds are

    z_i=x_i+i+1                    for j≤i<m,
    x_(m−1)+m ≤ z_m ≤ x_m+m,
    z_i=x_(i−1)+i                  for m<i≤j+k.

For the middle upper bound, the delayed endpoint sorts before
x_m+m+1 when m<j+k and is itself x_m+j when m=j+k.
Sorting cannot cross packet boundaries because starts increase
and the gaps permute the packet.

Reflect the strongest positive cut of each witness backwards.
Its upper ancestor at some i has negative strength ≥φ²−o(1).
It cannot be outside a packet or before its insertion, since
there the negative strength is at most 2+o(1). Thus i≥m
in a packet, called the parent of the witness's packet.
The bound z_i≥x_(i−1)+i forces

    −1−E_(i−1) ≥ φ²−φ−o(1) = 1−o(1).

Mark this rank i−1 as a **negative witness** of the parent.
It lies inside that packet, strictly after its own positive
witness. In fact i−1 cannot be j since E_j is positive,
and if i−1=j+1 the positive witness can only be j.

A negative witness in turn reflects backwards to a positive
upper mark of strength ≥φ−o(1). Such an upper mark can occur
only in a packet, at or before its insertion. After insertion
the upper strength is at most √5−φ+o(1). Outside a packet,
ordinary E_i≥φ−o(1) would give one of the following two cases.

* e_i=2 and f_i≤γ+o(1). The margin-four predecessor at gap
  i−1 has lower coordinate A_i+2.
* e_i=3 and f_i≥3−√5−o(1). Its lower coordinate is A_i+3.

Both phases at i−1 are bounded away from a rounding boundary.
In either case removing one fixed token and one from the
upper heap forbids ordinary gap i. This proves the restriction.

## Ordered counting

Opposite signs keep their strict rank order under reflection.
For upper indices i<l with a positive mark at i and negative
one at l, their cuts differ by at least z_l+1−z_i>l−i.
In the reverse sign order use B_l+1−B_i>l−i. Subtracting the
respective indices from the cuts therefore preserves order,
and the same holds backwards by bijection.

Call a packet productive if it receives a negative witness
from a child in the following band. Let C_t be the number
of productive packets in band t. The sign restrictions imply
both of these facts.

1. The negative witness of a productive packet in t comes
   from a packet in t−1 **strictly later than its parent**.
   Its own positive witness comes from a negative upper mark
   at or after the parent insertion. Its negative one comes
   from a later positive upper mark, impossible in the same
   packet after that negative mark.
2. If any packet of t follows that productive packet, the
   later packet's positive witness comes from a still later
   upper mark in t−1. Its parent must therefore be strictly
   later than the productive packet's parent. In this step
   the second parent could be the very packet supplying
   the intervening positive upper mark.

Thus the productive packets of t have distinct ordered
productive parents. Furthermore, if any packet follows the
last productive one in t, one additional productive parent
is required in t−1. In particular C_t≤C_(t−1). If equality
holds at a positive value, the last productive packet of t
has the last productive packet of t−1 as parent. Fact 1
requires a still later packet in t−1, hence
C_(t−2)>C_(t−1).

A nonincreasing sequence of finite nonnegative integers cannot
stay positive with this strict loss every two steps. Thus
eventually there are no productive packets, hence no packets
in subsequent bands. This proves the stated obstruction.

## Removing the density assumption for the one-hole obstruction

The second theorem holds without the assumption liminf Q(T)/T=0.
Assume bounded displacements, ordered predecessors and a minimum
one-token margin of at least four. Assume at most one temporary hole
is present from some time on.

Bounded displacement gives bounded total holes, hence finitely
many permanent ones. Shift by their number as before. A temporary
gap d skipped at a late rank i satisfies d=i+O(1) by the bounds
on the gaps and frontier, and is assigned at d+O(1). Thus the
packets have uniformly bounded lengths. After ignoring a finite
initial part, the decomposition into disjoint packets and ordinary
sites needs no band cuts. All arguments involving actual returns
use only that permanently missing gaps are never assigned. They
need no prior proof of permanent residue covers. The fresh
blocker bound still uses the minimum margin for this slice and
the three-unit margin along the ordered predecessor family.

Use U and L' as rankwise limsups. Inequality (1) of the rate
analysis, the reflection bounds and the entire two-witness
argument above hold globally at late ranks. To see why the
indexing causes no end effects, packets permute their own gaps,
all early upper coordinates are eventually past, and every
mark has its partner at index multiplied by φ or divided by φ
up to O(1). Each positive witness still has a parent packet at
rank i/φ+O(1), where i is the jump rank of the witness packet.
The constants are uniform by bounded displacements and lengths.

Let C(X) count packets with jump rank ≤X receiving a negative
witness from some child. This definition includes children beyond
the cutoff. Every such sufficiently late packet has a productive
parent. The ordering argument above injects any increasing list
of these productive packets into the increasing list of their
productive parents. There is a constant D such that

    C(X) ≤ C(X/φ+D)+D.

The additive term absorbs finitely many initial exceptions.
Iterating down to a fixed threshold above D/(1−1/φ) proves
C(X)=O(log X). Every packet, productive or otherwise, is within
bounded distance of φ times a productive parent, apart from
finitely many early packets. Each parent thus has bounded
multiplicity. All packet counts, and hence Q(T), are O(log T).
This supplies the missing zero lower density. The separated-band
argument above now proves eventual order.

No extra density assumption is needed in this version, but the
stated offset margin is a hypothesis. In particular the argument
does not infer that margin in a hypothetical positive-density
tail merely from bounded displacements.
