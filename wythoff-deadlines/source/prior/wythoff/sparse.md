# What bounded weighted fill history forces

Consider a fixed prefix K in the XOR-removal game. Assume all strict subprefixes are ordered. The conclusion here is a reduction to a displacement problem. It is independent of any argument ruling out the remaining displacements.

Use the full slice, including pairs where a variable heap lies below the fixed prefix. Write (x_n,y_n) for the losing pairs, by increasing x_n≤y_n, with n starting at 0. A fill uses a gap d_n=y_n−x_n below a previous maximum. Put

    R(t) = sum over fills with x_n<t of ((x_n+1)/t)^(1/4).

Suppose R(t) has finite lower limit. Choose arbitrarily large dyadic X with R(8X)≤B for a fixed B. These exist by rounding t down to a power of two and allowing a fixed factor in B. Write φ=(1+√5)/2.

**Conclusion.** There are only finitely many permanently omitted gaps, say h. Put δ=1 if gap zero occurs, 0 otherwise, and c=1−δ−2h. Use shifted rank j=n+h and denote X_j=x_n, Y_j=y_n, d(j)=d_n. For all large chosen X and X^(−1/2)≤a≤1, throughout aX≤X_j≤2X,

    |X_j−φj−c| + |d(j)−j| + |Y_j−φ²j−c| ≤ C a^(−1/4).       (A)

The constant is independent of a and X. In particular k previous dyadic bands cost only O(2^(k/4)). On every fixed range of bands the gaps equal shifted ranks apart from O(1) exceptions, and the lower endpoints agree with floor(φj)+c away from an arbitrarily small neighborhood of the rounding discontinuity and O(1) exceptions. Every immediate predecessor J satisfies c_J−c≥3.

Finally, take η=3/16. Unless K is ordered, on every sufficiently large chosen X **some** X_j in [X/16,X] has

    X_j−φj−c outside (−1−η,η).                               (B)

In particular one cannot pass to these scales and lose all significant defects.

This covers liminf Q(T)/log T finite, where Q counts fills. Indeed summing R(2^i) through i=m costs O(Q(2^m)) by a geometric series for each fill. A bounded average on a cofinal sequence gives arbitrarily late bounded terms.

## Counting estimates

Here are the elementary inputs, also derived in the earlier [offset theorem](../background/theorem.md). Each coordinate occurs in one pair and gaps are distinct. One processes unused x in increasing order, assigning the least gap d whose upper endpoint x+d and gap are unused and which is not excluded by an option in a smaller slice. These facts follow by symmetry, the single-heap and equal-removal moves, and induction on the sum of the fixed heaps for existence of the unique losing mate.

Let A(t),B₀(t) count lower and upper endpoints strictly below t, respectively. Their sum is t or t+1. Write D(t) for one plus the greatest gap starting below t, initially zero, and H(t)=D(t)−A(t) for the number of holes. A jump at x with d>D(x) increases H by d−D(x), and a fill decreases it by one. Let q(I) count fills starting in I. Use P(t)=t/φ−A(t) and N(t)=−P(t).

Ordered smaller slices J have lower endpoint a_J(d)=φd+c_J+e_J(d) at each sufficiently large gap, with distance of e_J(d) to [−1,0] tending to zero. One proof counts endpoints below a_J(d) using the bracket in the next section. The last reductions i and i XOR u, for fixed-prefix removal XOR u, change the signed gap by i−(i XOR u) in [−u,u]. Thus smaller-prefix exclusions at (x,x+d) are impossible above d>x/φ+C and periodic in x of fixed period L for x≥φd+C. For periodicity the thresholds for every present target have then passed, and only finitely many low bits of i matter. The single-prefix-heap hits with both variable heaps unchanged have also passed. Constants throughout may depend on this prefix, its strict subprefixes and B.

At a jump no candidate d≥D(x) has an earlier upper endpoint x+d. Thus the chosen d≤x/φ+C, enlarging C for rounding, and H(x+1)≤P(x)+C. Also D(t)≤2t+C by counting ordinary increments since the last jump.

For r=floor(v/φ) and w the first integer with w+A(w)≥t,

    N(v) ≤ max(P(r),H(r))+C,
    P(t) ≤ N(w)/φ+C+q([w,t)).

At most max(0,D(r)−(v−r)) of the starts below r can reach v by distinct gaps. This gives the first estimate from the lower bound on B₀(v). For the second, A(w)≤t−w+1. Every pair starting at or after w and ending below t has gap below t−w≤D(w), hence is a fill. Thus B₀(t)≤A(w)+q([w,t)), and w≥(t−N(w))/φ gives the estimate.

In particular

    P(t) ≤ H(t)/φ + C₁ + C₂ R(t).                            (C)

To prove it induct on t using r=floor(w/φ), t/4≤r≤t/2 for large t since t/2≤w≤2t/3+1. Substitute the first estimate into the second, use H(r)≤H(t)+q([r,t)), and apply induction at r. The resulting right side is bounded by H(t)/φ+C₁/φ+O(1)+C₂R(r)/φ+(1+1/φ)q([r,t)). Since R(t)≥4^(−1/4)(R(r)+q([r,t))) and 4^(−1/4)>1/φ, choose C₂ large and then C₁ large, including the base.

## Uniform local control before bounding the holes

On [aX,8X) one has R(t)≤B(8/a)^(1/4), and q([aX,8X))≤B(8/a)^(1/4). At a jump,

    H(x+1) ≤ H(x)/φ + C₁ + C₂R(x) + C.

Since H increases there, H(x+1)=O(a^(−1/4)) at every jump. Even without knowing H at other times, the total jump size in the band is O(a^(−1/4)). Stop just after the last jump and use the fill count to bound all increments. These statements hold also with a divided by any fixed constant, adjusting the bounds accordingly.

Let W be the indicator of a lower endpoint. The local form of the [substitution lemma](../background/substitution.md) now gives the following opportunity count. For two intervals I,I+d in [aX,6X) and any residue r modulo L,

    #{x in I : x≡r, W(x)=W(x+d)=1} ≥ κ |I| − C₃ a^(−1/4),   (D)

with κ=(2/φ−1−1/8)/L>0. To recall why, put F(t)=t+D(t), so t≤F(t)≤3t+C. The block [F(t),F(t+1)) implements the substitution 1→01, 0→1 except at a jump, a fill, the possible singleton, or a block containing a fill's upper endpoint. Each fresh upper endpoint is in its own block. Each exact p-fold block occurs in the classical Beatty lower-endpoint word, by applying this same construction to the ordinary Wythoff pairs. For fixed p large enough, both exact blocks have relative one-density within 1/16 of 1/φ on every residue, in the sense of an error at most the block length divided by 16L. This follows uniformly in translation from irrational rotation by L/φ.

At this fixed depth, the ancestors meeting I or I+d lie between aX/4^p and 6X for all large X. Any fill upper endpoint in a relevant complete block comes from a start at least aX/4^(p+1), by F(t)≤3t+C. Thus the total number of defective substitutions and total excess lengths from jumps there are O(a^(−1/4)). At each expansion a set of m indices has at most 2m children plus the jump-size sum. Marking defective p-fold blocks and the at most two clipped blocks per interval therefore costs O_p(a^(−1/4)) cells. For the clipped blocks count only descendants meeting the interval at each step. Inclusion-exclusion on the remaining counts gives (D).

## Permanent holes and bounded displacements

There are O(1) jumps and fills on [X,2X). Choose a subinterval [s,t) of length at least κ'X without either, for some fixed κ'>0. Every hole d<D(s) persists throughout, and was created at a jump x<s with chosen gap at most x/φ+C. Thus φd+C≤s+O(1), and both the stretch and its translate by d are below 6X. Apply (D) in the second half of [s,t) on the unblocked residue. At any simultaneous pair of lower endpoints, x+d has not been used, so d is available. The greedy rule must choose it or a smaller hole. Both contradict the ordinary stretch. Consequently every hole at s is permanently excluded by the smaller-prefix test after t.

If H(t) is sufficiently large, there can be no later jump. Up to a first later jump no fills are possible, so R only decreases, and the jump bound above would bound H immediately after that jump by a constant. This would give an ordered tail. Thus, unless already ordered, H(t)=O(1) along these cofinal cuts. For an ordered tail finiteness holds anyway. Every permanently missing gap is eventually below D(t), since D(t)≥A(t)≥t/2. Hence there are only finitely many such gaps. For large chosen X all have been accounted for at t, and H(t)=h. Each has a permanent periodic cover.

For earlier times z≥aX use H(z)≤h+q([z,t)); for later times through 8X add the jump bound. This gives H(z)=O(a^(−1/4)). As before this also holds with a divided by any fixed constant. The elementary estimates and (C) now show

    |P(z)| + |N(z)| + |D(z)−z/φ| = O(a^(−1/4))

on [aX,6X]. The upper gap bound d(j)<D(X_j+1) and the lower-coordinate bound in (A) follow at once.

For the reverse bound let x=X_j and d=d(j) be an actual fill. If x−φd exceeds a sufficiently large constant times a^(−1/4), take I=[x−s',x) with s'=ceil(C₄ a^(−1/4)). For C₄ chosen first and the excess sufficiently large, d<D(x−s') and x−s'≥φd+C. The gap d remains unused on I and the residue of x is unblocked there. Both I and I+d lie between aX/2 and 6X, using the upper bound on d. Every opportunity in (D) forces a fill of a smaller hole. Taking C₄ large gives more than the whole fill count in [aX/2,6X), impossible. This works uniformly since aX≫a^(−1/4) for the stated range. A nonfill already has d≥D(x). This proves (A).

## Ordinary brackets and the offset margin

Fix a>0. In any band aX≤x≤2X only O_a(1) ranks violate d(j)=j. Indeed a temporary hole present here was created by a jump only O_a(1) cells earlier. To justify this, a hole d created at z satisfies d≤z/φ+C. A hole old enough that x−φd exceeds a sufficiently large constant must already be permanent. If an eventual unblocked residue existed, the same argument on [x−s',x) as for a fill would force too many fills. A hole with no eventual residue is already permanently blocked by that time. This proves the claimed age bound on temporary holes without assuming their future filling times lie in the band. Consequently, outside O_a(1) neighborhoods of jumps and fills, H=h and the ordinary gap D(x)=j is used.

Write e_j=X_j−φj−c. Consider a lower endpoint x=X_j. Among upper endpoints, the transition from below x to above x is localized to indices near x/φ², since Y_i=φ²i+c+O_a(1) on any fixed enlarged band. Starts below x/4 always end below x for large x by F(z)≤3z+C, and starts beyond x end later. Thus unless one of the O_a(1) exceptional indices with d(i)≠i is within a fixed O_a(1) distance of x/φ², all upper endpoints below x are an initial segment, say through k−h in zero-based ranks. The transition is strictly bracketed by

    X_k+k < x < X_(k+1)+k+1.

Indeed those endpoints come from ordinary shifted gaps and are increasing there. No upper endpoint equals a large lower endpoint. Both bracket starts are at least x/4 and below x. Counting distinct coordinates below x now gives x=j+k+c. Using integer strictness in the bracket gives

    −1−e_(k+1)/φ ≤ e_j ≤ (−1−e_k)/φ.

This also proves the ordered-tail estimate used earlier. On such a tail the bracket holds outright for all large ranks. The distance of e_j from [−1,0] is at most the maximum of the two preceding distances divided by φ. The distances are bounded by induction from a finite segment and tend to zero by taking a limsup as both bracket indices tend to infinity.

For X_j in [X/2,X] and any fixed depth p, all ancestor starts are at least X/(2·4^p). At each level only O_p(1) bad brackets need be avoided. Each bad bracket has only O_p(1) descendants at any of these fixed depths since the parent ranks differ from j/φ by O_p(1). Using (A) at depth p and contracting back gives

    dist(e_j,[−1,0]) ≤ C₅ (4^(1/4)/φ)^p

apart from O_p(1) indices, where C₅ is independent of p. For each chosen p this holds for all sufficiently large chosen X. The ratio is strictly below one. The same reasoning applies on any fixed band inside [aX,2X] after adjusting the prefactor.

Now let J be an immediate predecessor removing one fixed token, with Δ=c_J−c. Suppose Δ≤2. Choose m in {1,2} of the parity of Δ. There is an open interval of phases where floor(φj)−floor(φ(j−1))=m and both φj and φ(j−1) are bounded away from integers. Take p large enough for the preceding estimate to force X_j=floor(φj)+c there. The predecessor endpoint at gap j−1 is likewise floor(φ(j−1))+c_J. By irrational rotation this interval occurs at a positive fraction of the consecutive ranks with X_j in [X/2,X], whose length grows proportionally to X by (A). Avoid the bounded number of errors and exceptional gaps. Then d(j)=j, and the two variable reductions i=m−Δ and i+1, with i even nonnegative, have XOR one. Together with the one fixed token these give a move between losses, impossible. Hence Δ≥3. Along an arbitrary reduction of m fixed tokens the bound adds to 3m by the same argument on the ordered smaller family.

## A significant displacement or order

Suppose every start x=X_j on [X/16,X] has −1−η<e_j<η. No jump occurs there. Indeed D(x)≥j, since H(x)≥h after all permanently omitted gaps are below the frontier. For a reduction of m≥1 fixed tokens with XOR u≤m, any target in that predecessor at a gap ≥j−u has lower endpoint larger than

    φ(j−u)+c+3m−1−η > φj+c+η > x,

using 1+2η+φ<3 and sufficiently large X. This covers an unchanged pair as well. Thus the fresh gap D(x) has no blocker, precluding any jump.

By the age bound for temporary holes there are no fills or temporary holes left on [X/8,X]. Consequently this entire stretch has d(j)=j and the indicated error bounds. Choose the first start at or above X/4 as the beginning of a certificate and the first at or above 3X/4 as its end. Such starts are within O(1) of their thresholds by (A) and bounded discrepancies of A. All starts below X/8 have upper endpoints below F(ceil(X/8))≤3X/8+O(1), smaller than the first certified upper endpoint φX/4+O(1). Later upper endpoints in the stretch increase strictly. The first certified upper endpoint is below the last certified lower endpoint. All gaps omitted below the final frontier have their permanent covers, and the last assigned gap equals the maximum. For ordered predecessors take fixed sufficiently late certificates with η=3/16. The offset inequalities just proved give the strict margins for all XOR moves, and the last certified gap can be taken arbitrarily large. This is the finite-witness criterion of the offset theorem. Equivalently, every next candidate of consecutive gap has its lower coordinate fixed by the bracket, whose contraction preserves the error band, and no prefix blocker can reach it by the same strict margins. This proves order and establishes (B) by contraposition.
