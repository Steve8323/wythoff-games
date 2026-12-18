# A deadline forbids both failure modes

Fix a nonempty prefix K of positive heaps in normal-play XOR Wythoff. Assume all strictly smaller prefixes are ordered. Use [the offset conventions](../prior/background/theorem.md). Let p be the minimum c_J over all one-token reductions. Suppose there is an integer B such that for every sufficiently large gap d, the lower coordinate of any losing pair with this gap satisfies

    x ≤ φd + p + B − 1 + o(1).                                 (1)

For at least two positive fixed heaps an explicit choice of B is

    B = min_{i≠j} c_(K−e_i−e_j) − p.

Indeed removing one token from each of two different heaps has XOR zero, so equal reductions of the final two heaps reach that smaller losing pair whenever x is at least its lower coordinate. The ordered-tail error bound in the offset proof gives (1). Any stronger deadline can be substituted.

## The result

Let δ₀ be one if a diagonal pair has already been found, zero otherwise. Let h₀ count **certifiably permanent** omissions, for instance by verifying a whole period of available XOR witnesses on smaller prefixes as in the offset proof. Define

    D₀ = p−1+δ₀+2h₀.

**If D₀≥4 and B≤10 then the gaps eventually increase by one.** The bound works with arbitrarily many heaps of arbitrary sizes. There is no sparsity or recurrence assumption. A stronger numerical version follows below. This is a sufficient criterion. It is not known here that all genuine games have the required margins or deadlines.

## Proof

Condition (1) implies bounded displacement by [Section 6, bounded-displacement argument](../prior/dense.md). In particular h, the number of permanently omitted gaps, is finite, and every temporary hole on the late tail has bounded age. We work in shifted ranks i=n+h with n the zero-based rank ordered by lower coordinate. Write

    c = 1−δ−2h,    D=p−c≥D₀,    E_i=x_i−φi−c,
    y_i=x_i+d_i,   z_i=upper endpoint in sorted order.

Here δ records whether a diagonal pair ever occurs. Both endpoints in the sorted lists are indexed with this same shift. Let G be the eventual maximum number of temporary holes open simultaneously, i.e. the limsup of this bounded integer quantity. At late rank i the number just after the assignment is the greatest gap assigned through i minus i, by counting distinct gaps and subtracting h. If G=0 the tail is ordered. If G=1 the [single-hole theorem](origin.md) gives order whenever D≥4. Thus it suffices to rule out G≥2.

Write U=limsup max(E_i,0) and L=limsup max(−1−E_i,0). The complement relation between the two lists gives

    φU = limsup max(φ²i+c−1−z_i,0),
    φL = limsup max(z_i−φ²i−c,0) ≤ U+G.                       (2)

Indeed the integer cuts between a coordinate and its ideal floor are paired with opposite cuts in the other list, dividing upper strength by φ as in [the cut reflection](../prior/wythoff/periodicity.md). This is an identity for complementary lists and needs no clean bands. The inequality follows from z_i≤x_i+i+G eventually, by counting through i.

At any late jump j reaching g temporary holes, the chosen gap is j+g. The gap j+g−1 was fresh, hence could only be blocked in a smaller prefix. Reducing M≥1 fixed tokens changes the signed gap by at most M. The first token raises the offset by at least D and the others by at least three each by order of the smaller family. The smaller lower coordinate is therefore at least

    φ(j+g−1−M)+c+D+3(M−1)−1−o(1).

The bound is weakest at M=1. If G≥2, jumps reaching G occur infinitely often by bounded age. Consequently

    E_j ≥ φg+D−2φ−1−o(1),     U ≥ u := φG+D−2φ−1 ≥ 3.          (3)

Select arbitrarily late i with z_i=φ²i+c−1−φU+o(1) by (2). Among the first i−h+1 sorted endpoints, one comes from a rank s with d_s≥i, since only i−h assigned gaps can be below i. Then

    x_s+i ≤ x_s+d_s ≤ z_i,   E_s ≤ φ(i−s)−1−φU+o(1).          (4)

All indices here tend to infinity. Let k=i−s. Since d_s≤s+G and E_s≥−1−L−o(1),

    G ≥ k ≥ U−L/φ−o(1) ≥ U−(U+G)/φ²−o(1).

Pass to a subsequence of constant integer k. The last bound is increasing in U, so at U=u we obtain

    k ≥ k₀ := ceil(u − (u+G)/φ²).

For G=2,D=4 this is ceil(3−5/φ²)=2. It increases weakly with G and D. In particular k≥2. Rank s cannot be a jump, since (3) at g=d_s−s≥k contradicts (4). It is either an ordinary advance of the frontier or a fill.

Let j be the most recent jump before s and g the hole count immediately after that jump. This jump is late, since there are holes at s of bounded age. Just before s the first fresh gap is at least d_s≥i. Thus at least k holes are outstanding, all of them inherited from j. They lie below j+g. In particular g≥k and the smallest such hole d satisfies d≤j+g−k. It cannot be d_s, since d_s≥s+k and there are at least k holes below i if the frontier is at least i. For precision, among gaps below i there are i−h nonpermanent ones, at most s−h of which have been used before s. Choose the smallest of these k or more unused gaps. It has d<i and is filled at some r>s. Hence (1), (3), and strict growth of the starts give, for w=s−j,

    w+1 ≤ x_r−x_j ≤ φ(j+g−k)+p+B−1 − [φ(j+g)+p−2φ−1] + o(1)
                      = B+2φ−φk+o(1).                        (5)

On the other hand E can fall at most φ−1=1/φ per rank. By (3) and (4),

    w/φ ≥ E_j−E_s ≥ φ(g−k)+D−2φ+φU−o(1)
                       ≥ D−2φ+φu−o(1).                        (6)

The durations are bounded integers. Taking a constant subsequence yields the **necessary deadline**

    w₀ = ceil(φ(D−2φ+φu)),
    B ≥ ceil(w₀+1+φ(k₀−2)).                                  (7)

At G=2,D=4 one has w₀=10 and B≥11, as claimed. Both lower bounds increase weakly in D and G, so substituting G=2 and any certified lower bound D₀≥4 is sufficient. For D₀=5,6 the required B is at least 15,21 respectively. This proves the theorem.

## Application

[apply.py](apply.py) uses integer arithmetic in Z[φ] and the certified predecessor tables only. It obtains δ₀ from parity of the provisional offset and h₀ from retired holes alone. A still outstanding hole contributes nothing to D₀. The application never assumes the provisional offset is the true one. The proof can certify a prefix before it has a visibly ordered final window.

## Sharper uniform bound

**Corollary. D₀≥4 and B≤15 suffice.** Keep all the hypotheses of the result, in particular order of every strict predecessor.

We have already treated G≤1. For G=2 and D≥5 use the [two-hole theorem](two.md). For G=2 and D=4 split at U=3φ−1. Strictly below the split use [suffix contraction](four.md). At or above it [Section 6 of the two-hole proof](two.md) requires B≥16. These arguments use only bounded displacement, the margin, the stated hole count and, in the last case, the deadline.

For G≥3 the respective minima for (D,G)=(5,3) and (4,4) in (7) are both 21, so the only possible combination is D=4, G=3. Here u=3+φ, k₀=2 and w₀=14. Equations (5) and (6) give k=2, w=14, B=15, and g=k. Indeed k≥3 would require B≥17, and g>k would increase the real lower bound on w by at least φ² to more than 15. The hole d selected above is at most j. Returning to the unsimplified estimates gives

    15 ≤ x_r−x_j ≤ B+3−E_j−φ(j−d)+o(1) ≤ 15+o(1).

Thus d=j and x_r=x_j+15 on the late subsequence, and E_j→3. At gap j+1 a predecessor of margin four has its ideal real lower coordinate at x_j+φ+1+o(1). Its integer lower coordinate is exactly x_j+2 eventually by the ordered error bound. From the returning pair (x_r,x_r+j) remove one token from that fixed heap and 13 and 12 from the two variable heaps. The XOR is zero and the target loses, which is impossible. This finishes the boundary case.

## A different exclusion without any certified margin

**If B≤7, every failure has positive lower density of fills.** Assume (1) and order of the strict predecessors. If liminf Q(T)/T=0, [the displacement and margin argument](../prior/dense.md) gives D≥3, and the preceding corollary disposes of D≥4. At D=3 a failure would give a chain by [the first-chain theorem](origin.md) and [its isolation proof](fast.md). With A_j=floor(φj)+c and {φj}→2−φ, the return at gap j has lower coordinate at least A_j+10. Indeed the smallest possible even collision-free offset is 2 ceil(φ³)=10. But (1) bounds the coordinate by A_j+{φj}+D+B−1+o(1), eventually strictly less than A_j+10. This excludes every zero-lower-density failure, regardless of the number of chains.

This last test alone would leave open positive lower density. The [finite packet calculation](tiles.md) below dispenses with the density assumption at D=3. The count of 741 in apply.py uses only the initial bound (7) and the one-hole theorem for D≥4.

## At margin three a short deadline permits at most one hole

**If D=3 and B≤7, then G≤1, without a density assumption.** In combination with the preceding result this would require positive lower density of disjoint one-hole packets for a failure. For this conclusion a lower bound D₀≥3 suffices, as D>3 was already handled.

Suppose G≥2 and repeat the argument of (2)–(7). Now u≥2 and k₀≥1. To check that s is not a jump, its gap would reach g≥k and (3) would give E_s≥φk+2−2φ−o(1), contradicting (4) since U≥2. Thus (5) and (6) still hold. For G≥3, already at G=3 we get k₀=2 and w₀=10, impossible. Hence G=2. With j,s,r,d,g,k,w as above put

    t=x_r−x_j,   q=x_s−x_j−w ≥ 0.

Pass to a subsequence fixing all the bounded integer differences. Equations (5) and (6), retaining q, give

    w+q+1 ≤ t ≤ 7+φ(2−k),    w/φ ≥ 3+φ(g−k)+q.

If g>k these imply w≥8 and t≤8, impossible. Hence g=k and d≤j. The bounds also give w≥5 and q=0, since q≥1 requires w≥7 and t≥9. In particular x_(j+a)=x_j+a through a=w. There are no intervening fills through s, since the hole count is k just after j and at least k before s, s is not a jump, and d_s≥s+k. Thus d_(j+a)=j+a+k throughout. We also have

    t ≤ 9−E_j−φ(j−d)+o(1).

When k=2, E_j≥2−o(1) gives d=j and t=6 or 7. At t=6 the upper endpoint collides with that of rank j+2. At t=7, E_j→2, so a margin-three predecessor at gap j+1 has lower exactly x_j+2. Variable removals 5 and 4, together with one fixed token, forbid the return.

When k=1, the hole created at j is d=j. Here 5≤w≤7, and by (4) and the last deadline

    E_j ≤ min(w/φ−φ²,8−w)+o(1) ≤ 1.1+o(1).

The fresh gap j was blocked at x_j. A reduction of M≥2 fixed tokens would need E_j≥5−2φ−o(1)>1.1. A single-token removal keeping the variable heaps unchanged or targeting gap j+1 is also too expensive. Thus a one-token predecessor at gap j−1 blocks x_j by an even nonnegative first variable reduction. This same test blocks x_j+t for even t. For odd t≤8 the upper endpoint collides with rank j+(t−1)/2, which lies in the consecutive run. All possibilities fail, as claimed.
