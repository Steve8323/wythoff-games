# A logarithm-squared test using only the smaller coordinate

This note concerns the **reindexed** version in [Sun and Zeilberger, §3](https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y2004_p225.pdf#page=5). For the background and the previous logarithmic test see [the earlier proof](../background/theorem.md). The conclusion here is an equivalence. We have not proved its new hypothesis for every slice.

## Statement

Play normal-play N-heap Wythoff. A legal move reduces one heap by any positive amount, or removes any nonzero vector of nonnegative amounts whose bitwise XOR is zero. Fix any list K of N−2 heaps. Use all losing pairs (x_n,y_n), 0≤x_n≤y_n, of the two remaining heaps, by increasing x_n, starting at n=0. The sorted-game convention of discarding x_n<max K changes only a finite prefix and a rank shift. Put δ=1 if a pair has equal coordinates, 0 otherwise, and φ=(1+√5)/2.

Say the slice is **ordered** if eventually d_(n+1)=d_n+1 for d_n=y_n−x_n. Suppose all strictly smaller slices (obtained by removing fixed tokens) are ordered. For each such slice J, let c_J=1−δ_J−2h_J where h_J is the number of gaps omitted forever.

Choose any integer h≥0 and set

    c=1−δ−2h,   u_n=φ(n+h)+c,   v_n=u_n+n+h,
    X_n=floor(u_n),                 Y_n=floor(v_n).

Require the compatibility inequalities c_J−c≥3 for each one-token predecessor. Define

    E_h(m) = #{n<m : x_n ≠ X_n}.

**Theorem.** Exactly one of the following happens for the chosen h.

1. The slice is ordered with shift h and E_h(m)=O(log m).
2. E_h(m)≥b(log m)² for all sufficiently large m, for some b>0.

In particular the unrestricted conjecture is equivalent to finding, inductively for each prefix, one compatible h with liminf E_h(m)/(log m)²=0. This test contains **no observations of late gaps or upper coordinates**. The diagonal flag and the smaller-slice constants enter the choice of h. Compatibility is necessary for order by the parity proof in [the earlier theorem](../background/theorem.md). If a first counterexample exists, the second conclusion holds for every compatible h. Constants and onset times are allowed to depend on K and h.

The previous test concerned the number of returns to skipped gaps. The two tests count different events. We are not claiming a logarithm-squared bound for returns.

## 1. From sparse lower errors to exact order on long intervals

We use the following elementary facts. Single-coordinate moves and induction give a pairing of the nonnegative integers, with a diagonal pair counted once in the partition. Equal reductions forbid a repeated gap. At each unused x the greedy rule takes the least gap not excluded by a used gap, a previously used upper coordinate, or a losing option in a smaller prefix. For a fresh gap larger than all previous gaps the upper coordinate is automatically free. These facts and the signed-gap option test are proved in [the construction](../background/theorem.md).

Write z_n for the **sorted** upper coordinates. In general z_n need not equal y_n. In the ideal lists X,Y, the numbers of entries strictly below a sufficiently large integer T add to T+δ. Indeed the first indices with X_n≥T and Y_n≥T are ceil((T−c)/φ)−h and ceil((T−c)/φ²)−h, whose sum is T−c+1−2h. Thus the ideal lists are complementary at every sufficiently large cell, with exactly the correct total count. The same holds for x,z by the pairing.

Suppose along an unbounded sequence of m that

    B=1+E_h(m)=o((log m)²).

All estimates below use such m. Constants implicit in O are independent of m. We give the localization details because a single lingering hole or a displaced upper endpoint could otherwise invalidate the test.

* Through rank m/2, x_n=X_n+O(B). Use a correct rank at most B places away on either side, or zero for a missing left boundary. Through cuts T≤m/2 the lower counts differ by O(B), so the same holds for the upper counts and z_n=Y_n+O(B) through rank m/10. For example z_n≤3n+O(B) in this range. The number of wrong z_n here is O(B²). Indeed the sum over T≤m/2 of absolute differences in ideal and actual lower counts is ≤O(B²), by charging each exceptional rank its O(B) displacement. The same holds for the upper counts, up to a constant on the initial cells. For sorted lists this sum counts individual integer displacements truncated at the cutoff, since crossings in opposite directions at one cut cannot coexist.
* At most h gaps are missing forever. For l=floor(m/10), the sum of the smallest l upper coordinates is at least the sum of the smallest l lower coordinates plus the sum of the smallest l used gaps. This holds by taking the actual pairs ending at those l upper coordinates. Yet the first two sums differ by sum over n<l of (n+h), up to O(B²). If any h+1 fixed gaps were permanently missing the third sum would exceed this by at least l−O(1), a contradiction.
* Let D_n be one plus the largest gap used before rank n, or zero initially. Then n≤D_n≤n+O(B) through rank m/10. The lower bound is distinctness. If the chosen gap exceeds D_n it is at most x_n/φ+O(1), because all sufficiently large fresh gaps above that threshold avoid every smaller-slice blocker. Indeed reducing M fixed tokens changes the signed gap by at most M and earlier ordered slices have first coordinates φd+O(1). Otherwise the frontier increases by at most one. In particular the number of holes below D_n is O(B).
* There is a constant C such that every hole d≤n−CB at a cut n≤m/10 is permanently missing. For each gap d and starts x≥φd+C₀, the smaller-prefix test is periodic in x modulo a fixed power of two L. Every relevant earlier target has then become reachable as far as the coordinate threshold is concerned, and only the XOR residue tests remain. Isolated single-prefix hits are past. Enlarge C₀ to cover the finite exceptions. If d can be filled at rank n or later, some residue is open. Take an interval I of length AB immediately below x_n, for a sufficiently large fixed A, then take C sufficiently large relative to A. Throughout I we have x≥φd+C₀, and d was already below the frontier before the start of I, since that starting rank is at least n−AB−1. If n<CB the claim is empty.
  
  In any sufficiently long interval and on any specified residue modulo L the ideal lower endpoints have relative density 1/φ up to a uniformly small error. This follows from irrational rotation by L/φ or the [elementary rotation proof](../background/substitution.md). Thus by 2/φ>1 there are ≥κ|I|−O(B) values x in the open residue with both x and x+d actual lower endpoints, for a fixed κ>0. Both intervals lie below m/2 and changing B entries costs at most 2B cells in each. At each such x the greedy rule must take a gap smaller than d since d remains unused. All these distinct gaps were holes already at the start of I. There are only O(B) of them. Choosing A sufficiently large yields a contradiction.
  
  Consequently every actual gap assigned at rank n≤m/10 satisfies |d_n−n|=O(B). Every nonpermanent hole at that cut lies within O(B) of n. The same argument shows that any permanently omitted gap must ultimately have a complete periodic cover. Otherwise take arbitrarily long I in the sparse samples with that same open residue. There are only finitely many smaller gaps to choose.
* On a stretch of correct x_n, the fresh candidate n+h is never blocked by a smaller prefix for all large n. Indeed a target reached by reducing M≥1 fixed tokens has lower coordinate at least φ(n+h−M)+c+3M−1−o(1)>u_n, by adding the compatibility inequalities along the chain. Thus if D_n≤n+h, the chosen d_n≤n+h. If D_n>n+h, D_n itself passes the same test, giving d_n≤D_n. Hence the positive part of D_n−n−h cannot increase on that stretch.
  
  Moreover it vanishes after O(B) consecutive correct ranks. Otherwise throughout those ranks D_n>n+h and there are no new holes. At the end there are at least h+1 old holes, all necessarily permanent by the preceding age estimate and the upper bound on the starting D. This is impossible. Now if z_n=Y_n and x_n=X_n in this interior, we must have d_n=n+h. For d_n<n+h, the previous n upper endpoints are all strictly below Y_n since D_n≤n+h and the x's increase. The new one would also be below Y_n, contradicting z_n=Y_n.

We have proved that except at O(B²) ranks in the central range [m^(1/3),m/10], x_n=X_n, z_n=Y_n and d_n=n+h simultaneously. Indeed each bad lower rank spoils at most O(B) following ranks before the frontier argument applies. There is a stretch much longer than B with all three equalities. At its midpoint D_n=n+h and the h holes are all old, hence permanent. Thus exactly h gaps are missing forever. Here and below permanent gaps are below the frontier at all sufficiently large ranks. In particular D_n≥n+h there. Any jump, meaning d_n>D_n, requires

    x_n−u_n ≥ 3−φ−1−o(1) > 1/8.                            (1)

This follows by testing the candidate D_n itself. If blocked, a smaller-slice target must have first coordinate ≤x_n. The lower bound on that coordinate just proved gives (1).

## 2. Discrepancies in successive bands

Mark the integer cuts between each actual and ideal coordinate. A lower mark at rank i is positive if u_i<T≤x_i and negative if x_i<T<u_i. Its strength is |T−u_i|. Define upper marks the same way with z_i,v_i. Use sufficiently large indices so the reference quantities are irrational. Order the marks by rank, then by increasing T.

The two lists are complementary. An upper mark (i,T) corresponds bijectively to the opposite lower mark

    (j,T),     j=T+δ−1−i,     u_j−T = (T−v_i)/φ.              (2)

This is just reflection of the excess or deficit in counts at the cut T. Both pairs of counts sum to T+δ. In particular strength is divided by φ. A rank has at most one mark of strength ≤τ=1/8, since the integer cuts on one side are spaced by one. We call such marks weak, and larger ones strong.

Use consecutive bands of rank indices with boundaries b_l=floor(φ^l b), starting at b of size m^(1/3) and ending below m/20. There are Θ(log m) bands. The boundaries can be chosen so that within distance C'B of each, all three equalities in Section 1 hold, for any fixed sufficiently large C'. For instance vary an integer b between 2m^(1/3) and 3m^(1/3), keeping a common number of bands. For each boundary each exceptional rank rules out O(B+1) choices of b. In total O(B³ log m) choices are excluded. This is smaller than the available range.

For these bands every upper mark in one band corresponds by (2) to a lower mark in the next, and conversely, for adjacent full bands. Indeed j=φi+O(B), and conversely i=j/φ+O(B), with no marks in the wide boundary neighborhoods. The displacement estimates apply also just outside the bands. At either boundary n, earlier gaps are all <n+h and later assigned gaps are all ≥n+h by the O(B) bound, the clean neighborhood, and permanence of the h earlier holes. More explicitly D_n=n+h by the clean stretch, all its holes are permanent, and n prior gaps have been assigned. Earlier upper endpoints are less than every subsequent one until the first exchange of gap order, and in particular the sorted and unsorted cuts agree there.

### Propagation of the initial weak marks

At the beginning of a band let p be the number of weak marks before the first strong lower mark. If there is no strong mark, p counts all the lower marks in the band. The following two properties are decisive.

* Those p marks are the initial p marks of the next band after transport, in the same order, each with strength divided by φ.
* If a first strong mark exists, it too survives immediately after them with its strength divided by φ. Its strength **before** division is at most 1+τ.

Here transport means shifting a cut T at i by i+h to the upper list, then applying (2). We justify the possible effects of a jump and a reordering of upper endpoints explicitly.

Before the rank i of the first strong mark there are no jumps by (1). There are no outstanding temporary holes at the boundary. Thus all ranks l before i use d_l=l+h, and z_l=y_l=x_l+l+h. The latter equality holds since at each such l every later assigned gap is larger. These ordinary ranks shift marks unchanged to the upper list. At i, if the first strong mark is negative, x_i<u_i and the same argument applies. If positive, all earlier gaps up through i+h−1 except permanent holes have been used. Thus z_i≥x_i+i+h, since every remaining start and gap is at least x_i and i+h respectively. So the positive marks through that first strong mark remain unchanged at the beginning of this upper rank even if the assigned gap jumps. If all marks are weak the entire band is ordinary.

For positive marks the first strength exceeding τ is ≤1+τ by unit spacing. At a negative rank the first cut is x_i+1. The preceding rank has only weak marks or none and so x_(i−1)≥u_(i−1)−1−τ. Using x_i≥x_(i−1)+1 gives u_i−(x_i+1)≤φ−1+τ. In particular this proves the strength bound.

It remains to check ordering after (2), which does not preserve the order of arbitrary lists of marks. For an inherited upper mark (i,T) in the specified prefix and a later upper mark (i+k,T'), k≥1, one has T'>T+k. For a later positive mark this follows from T'>v_i+φ²k and T≤v_i+1+τ. For a later negative mark use T'≥z_(i+k)+1. If the inherited mark was positive, z_i≥T and strict increase suffices. If negative, T=z_i+1 because it is the first cut of that rank. Also z_(i+k)≥z_i+k+1, since rank i used the ordinary gap and both coordinates x and gaps of all later pairs are strictly larger. For marks at the same rank the T order suffices. Thus no later mark precedes or ties any of the transported prefix ranks. This proves both properties.

It follows that p cannot decrease across full adjacent bands. After a fixed number of bands a first strong mark must join the weak prefix. More precisely take l₀ with (1+τ)φ^(−l₀)≤τ. Until p increases, this same mark stays the first strong one, so p increases within l₀ steps if the bands continue that far.

## 3. The dichotomy

If a full band contains no strong lower mark, every rank there is ordinary. Its errors satisfy −1−τ≤x_i−u_i≤τ. Two or more consecutive such bands give the ordered-tail certificate from [the earlier proof](../background/theorem.md), with η=3/16. Indeed the end-to-start ratio tends to at least φ², larger than the φ needed for the first upper endpoint to fall below the last lower endpoint. The clean starting boundary and gap order make all earlier endpoints smaller. The missing gaps have their permanent covers, and the parent margin holds since 1+2η+φ<3. This forces order with the prescribed shift.

Otherwise every two consecutive bands contain a strong mark. Then p grows by at least one in each l₀+2 consecutive transitions. The initial weak marks within one band lie at distinct wrong lower ranks. Summing p over Θ(log m) bands yields E_h(m)=Ω((log m)²), contradicting the hypothesis.

Conversely, on an ordered tail the error counts are O(log m). For completeness, for gap d let a(d)=floor(φd)+c+ε_d. The ordered bracket gives t=floor(d/φ)+ε_d and a(t)−c<d≤a(t+1)−c, with ε eventually in {−1,0,1}. Writing t₀=floor(d/φ), a negative error requires ε_(t₀)=1 and d=floor(φt₀)+1. A positive error requires ε_(t₀+1)=−1 and d=floor(φ(t₀+1)). Thus each error has at most one successor, growing by a factor tending to φ. Only finitely many chains originate in the finite starting segment. This proves the first alternative and completes the proof.

