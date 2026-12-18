# A sharp offset test and a dichotomy for the reindexed conjecture

These are local mathematical results. The last step of the universal conjecture remains open. The arguments concern [Sun and Zeilberger's reindexing, §3](https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y2004_p225.pdf#page=5), in the game of [Fraenkel, §4.3](https://library.slmath.org/books/Book70/files/1002.pdf#page=16). [Sun, 2005](https://doi.org/10.1016/j.disc.2005.07.001) establishes the implication from the mex and gap condition to the golden-ratio estimate, as clarified by [Fraenkel, p. 51](https://library.slmath.org/books/Book70/files/1002.pdf#page=17). We give the needed estimates directly.

## Results

Fix an arbitrary finite list K of heaps. Use normal play, with a move either reducing one heap or removing a nonzero vector of nonnegative amounts of XOR zero. Write the losing pairs in the last two heaps as (x_n,y_n) in increasing order of x_n, with 0≤x_n≤y_n. Keep even the pairs with x_n below the largest fixed heap. Ranks start at zero. Write d_n=y_n−x_n. Deleting the finite initial segment to impose the usual size ordering does not affect eventual unit increments.

Call a pair a **fill** if its gap is below a previous maximum. Let Q_K(T) count fills with x_n<T. Denote by J≤K all coordinatewise subprefixes, allowing permutations and deletion of zeros. Say that K is ordered if d_(n+1)=d_n+1 for every sufficiently large n. Let φ=(1+√5)/2.

1. If K and J are ordered and J is obtained by removing just one token from K, their eventual lower-coordinate offsets obey **c_J−c_K≥3**. The constant 3 is attained. For an ordered family the bound adds along every chain. In particular the number of gaps missing in a full ordered slice is at least ceil(3 sum(K)/2) if all its subprefixes are ordered.
2. There is a **necessary and sufficient finite-witness criterion** for every J≤K to be ordered. One searches for a simultaneous finite window, using only ordinary move tests and integer inequalities. Every ordered family eventually passes. This gives a procedure recognizing success, with no guarantee of termination on failures.
3. For any K, exactly one of the following holds.
   * Every J≤K is ordered, hence the sum of their Q_J(T) is bounded.
   * Some J≤K has Q_J(T)≥c log T for every sufficiently large T, for a constant c>0 depending on J.

Consequently the universal conjecture is equivalent to the much weaker-looking assertion that for each finite K, **liminf Q_K(T)/log T = 0**. In particular a first counterexample cannot have just one fill at each doubly exponential scale. This says nothing about the conjecture being true simply because a computed prefix has few fills.

## Greedy construction

For any fixed heaps except the last there is exactly one last heap making a loss. Uniqueness follows by a single reduction. For existence induct on the sum of the fixed heaps. Each move reducing fixed heaps has one possible losing last coordinate at the target and at most two possible reductions on that coordinate, zero or the XOR of the other reductions. These rule out finitely many source coordinates. If no last coordinate lost, then beyond those exclusions no move could lead to a loss. The zero fixed row is immediate. Symmetry now gives an involution. Each coordinate is used once, and equal reductions exclude a repeated gap. There is at most one diagonal pair.

Take the least unused coordinate x and assign the least available gap d≥0. Exclude all used gaps, previous upper endpoints x+d and all losing moves to a smaller prefix. These exclusions are exact by the single and equal reductions in the same slice. In particular a proposed smaller y than the true mate, if it passed, would have no losing option. A strictly smaller prefix J reached with removal XOR u and exactly one changed heap can block by an unchanged losing pair. For an XOR move reducing the last two by i and i XOR u respectively, the signed target gap is d+v with

    v = i−(i XOR u) = 2(i bitwise-AND u)−u.

Look up the signed target's first coordinate a in J, reversing the pair if necessary. The test is x≥a and ((x−a) bitwise-AND u)=(u+v)/2. In particular |v|≤u, and for each fixed d this test is periodic in x once all finite thresholds have been reached. A common period L is any power of two strictly exceeding all u.

## Ordered intervals, offsets and the sharp three-token bound

Write A(t), B(t) for the number of lower and upper endpoints below t. Let D(t) be one plus the largest gap seen at starts below t, or zero initially, and H(t)=D(t)−A(t). This counts the missing gaps below D(t). At a new start x with gap d, H increases by d−D(x) if positive (a jump), decreases by one at a fill, and otherwise stays constant. Let δ=1 if gap zero occurs, 0 otherwise.

On an ordered tail write h for the final H. Index the pairs by their actual gap d, writing a(d), b(d)=a(d)+d. Set

    c = 1−δ−2h,       e(d) = a(d)−φd−c.

Beyond all finite exceptions, b increases in steps of at least two, so a increases by one or two. For x=a(d) large enough, let t be the last gap with b(t)<x on that ordered stretch. Then b(t)<x<b(t+1). Counting the coordinates below x gives x=d+t+c, as there are d−h lower and t+1−h upper endpoints and δ duplicates. The integer strict inequalities give

    −1−e(t+1)/φ ≤ e(d) ≤ (−1−e(t))/φ.                        (1)

Thus the distance from e(d) to [−1,0] is at most 1/φ times the larger of the two earlier distances. It is bounded by induction and tends to zero since t→∞ and both indices are earlier. This proves that away from any fixed neighborhood of the endpoints of the fractional part interval, a(d)=floor(φd)+c for all large d. It also gives the ±1 estimate without citing an asymptotic theorem.

For a one-token predecessor J write Δ=c_J−c_K. The step floor(φd)−floor(φ(d−1)) takes values 1 and 2 on two open phase intervals of positive length, even if we require both fractional parts to stay a small fixed distance from integers. By irrational rotation both intervals recur indefinitely. Choose the step m in {1,2} of the parity of Δ. If Δ≤2, then i=m−Δ is even and nonnegative. For infinitely many d we have a_K(d)−a_J(d−1)=i. Removing one fixed token and amounts i,i+1 from the two variable heaps reaches the losing pair of gap d−1 in J, since i XOR (i+1)=1. Impossible. Hence Δ≥3. Starting from c_empty=0 and summing proves the missing-gap assertion. The certificate for K=(1,1,1,1,1,2) has c=−33, while its predecessor (1,1,1,1,2) has c=−30.

## A finite certificate, including necessity

In a finite downward-closed family process prefixes by total. For each prefix use direct greedy play through a last gap F. Choose s≥2 with s<F and a rational η>0. Require the following.

* The gaps s through F form the entire final stretch in that order. Earlier assigned pairs have both endpoints below the corresponding endpoints of the pair at s. Require D=F+1 at the cutoff so that no earlier pair has a larger gap. All missing gaps below F are smaller than s. Count them as h. The error e(d) lies strictly between −1−η and η for s≤d≤F. Require b(s)<a(F) and F>2.
* Each missing gap is blocked in every x residue by a smaller-prefix XOR move already available at or before a(F). This also fixes δ.
* For each reduction to J of XOR u require F+1−u≥s_J and

      c_J−c > 1+η+η_J+φu.                                  (2)

**Sufficiency.** For the next d, the least unused coordinate x follows the last a by at most two since previous upper endpoints above a(F) are separated by at least two. The bracket b(s)<x<b(d−1) follows. All the counting giving (1) applies to this proposed x. Thus its e is in the band. Its upper endpoint exceeds all previous ones. Every blocking target in J has positive gap ≥d−u and lower coordinate strictly above φ(d−u)+c_J−1−η_J, hence above x by (2). The unchanged-pair single move is included by the same inequality. All smaller gaps are assigned or permanently blocked. The candidate is therefore accepted. Induct on d and then on the family.

**Necessity.** Suppose every slice is ordered. Use η=3/16 for all slices. A transition reducing M≥1 fixed tokens has c_J−c≥3M and u≤M. Since 1+2·3/16+φ<3, (2) holds. Equation (1) supplies arbitrarily long valid windows. The only issue is the missing gaps. If a fixed missing d has an unblocked residue for all sufficiently large x, choose x on that residue with both x and x+d lower endpoints. Such x exist arbitrarily far out. Indeed the lower endpoint set differs in density zero from floor(φn)+c by (1) and equidistribution of {φn}. In each residue it therefore has relative density 1/φ, including after translation by d, and 2/φ>1. This uses just irrational rotation, also proved in the [residue lemma](substitution.md). At those x, d would be available and smaller than the actual gap, a contradiction. Thus each missing gap has a complete periodic cover. The finite single-coordinate hits cannot supply that cover. Taking the window sufficiently late gives every required witness.

## Why rare fills suffice

It suffices to consider a first failure K, meaning that all strictly smaller prefixes are ordered. We show that a sufficiently long multiplicative interval without fills, preceded by a bounded weighted history of fills, forces permanent order. The constants below depend only on K and its predecessors.

Write P(t)=t/φ−A(t), N(t)=−P(t). Let q([a,b)) count fills starting there. Two estimates will be used. With r(v)=floor(v/φ), and w the first integer with w+A(w)≥t,

    N(v) ≤ max(P(r(v)), H(r(v)))+O(1),
    P(t) ≤ N(w)/φ + O(1) + q([w,t)).                       (3)

Indeed, A+B=t+δ(t) with δ(t) zero or one. From starts below r=r(v) at most max(0,D(r)−(v−r)) upper endpoints can reach v, by distinct gaps. This gives the first estimate. For the second, A(w)≤t−w+1 and any pair starting at or after w and ending below t has gap below t−w≤D(w), hence is a fill. Use B(t)≤A(w)+q([w,t)) and w≥(t−N(w))/φ. We also have t/2≤w≤2t/3+1 since t/2≤A(t)≤t.

At every jump at x,

    D(x) < d ≤ x/φ+C,        H(x+1) ≤ P(x)+C.               (4)

All fresh gaps ≥D(x) have a free upper endpoint. A sufficiently large gap above x/φ+C−1 cannot hit any earlier prefix by the bounded errors of those slices and |v|≤u. This proves (4), enlarging C for rounding. It also gives D(t)≤2t+C by summing ordinary increments since the last jump.

For t≥1 define

    R(t) = sum over fills x<t of ((x+1)/t)^(1/4).

We claim

    P(t) ≤ H(t)/φ + C₁ + C₂ R(t).                            (5)

To check this let r=r(w), so t/4≤r≤t/2 for all sufficiently large t. Use (3), H(r)≤H(t)+q([r,t)), and induction on r. The resulting bound is H(t)/φ + C₁/φ + O(1) + C₂ R(r)/φ + (1+1/φ)q([r,t)). But R(t)≥(1/4)^(1/4)(R(r)+q([r,t))) and (1/4)^(1/4)>1/φ. Choose C₂ large, then C₁ large enough also for the finite base. This proves (5).

### A long interval of ordinary starts

Suppose R(T)≤1 and there are no fills in [T,BT), where the fixed multiplier B will be chosen sufficiently large. Then R(t)≤1 there. At a jump, (4) and (5) bound H just after that jump by a constant C₃ depending only on the slice, since H can only increase there. Throughout this interval H is nondecreasing. Thus there are at most C₃ jumps. If H(T)>C₃ there are none. By splitting into a fixed number of multiplicative blocks we can find [S,MS) with neither jumps nor fills, for any prescribed fixed multiplier M made available by choosing B large enough.

On [S,MS) write h=H(S). Every missing gap there is <D(S)≤2S+C. By taking M sufficiently large, **all these missing gaps must be permanently blocked**. Here are details independent of h. For x≥φd+C' the smaller-prefix exclusion test for a missing gap d is periodic with fixed period L, since predecessor coordinates are bounded above by φd+O(1) and the unchanged-pair hits are past. If a residue survived, take I=[bS,2bS) far enough inside the interval. The lower-endpoint word W satisfies the exact substitution 1→01, 0→1 on blocks [F(x),F(x+1)), F(x)=x+D(x), once earlier upper endpoints are past. Specifically, all starts before S have upper endpoint below F(S). Inside the ordinary stretch each new upper endpoint is its own block's first symbol. No later start can affect a block lying entirely inside [S,MS). Thus the local residue lemma in [substitution.md](substitution.md) applies with no defects to I and I+d at any fixed depth p, up to the two clipped boundary blocks of each interval. Choose p there for ε=1/16, then b large enough that F^p(S)<bS and bS>φ(2S+C)+C', then M>4b+10. Such fixed b exists by D(t)≤2t+C. All blocks used are inside the stretch for large S, apart from harmless clipping which can be discarded. The two sets of lower endpoints in the proposed residue have intersection of size at least (2/φ−1−2ε)|I|/L−O_p(1)>0. Then d would be chosen or a still smaller gap filled. Both contradict the ordinary stretch. This proves the permanent cover.

If h>C₃, no later jump is possible. Before a first such jump the permanent cover excludes all fills, so R stays ≤1 and the jump bound still applies. Thus the tail is ordered.

If h≤C₃, (3) and (5) give bounded P and N beyond 2S within the stretch. Consequently a(d)=φd+O(1) for the ordinary starts there, uniformly in S. Once x exceeds all pre-stretch upper endpoints, equation (1) applies using the same c throughout, since h is now fixed and all old holes are permanent. More explicitly all upper endpoints of starts below 2S are <F(2S)≤6S+C. At x≥10S the bracketing endpoints come from starts ≥2S and earlier than x. Each bracket index has start at least x/4 for sufficiently large S, since b(t+1)>x gives a(t+1)≥(x−C)/3 from F(z)≤3z+C, and a(t)≥a(t+1)−2 above the early upper endpoints. Thus after a fixed number of enlargements by a factor of four, (1) makes the distance to [−1,0] less than 3/16. By further fixed enlargements it can be made arbitrarily small. These choices depend only on the uniform error bound, not S.

If some immediate predecessor violates the three-token condition for this c, the two phase intervals in the parity argument above now give a forbidden move inside a sufficiently late part of this stretch. They can be chosen a fixed positive distance from all relevant breakpoints, and irrational rotation visits both on every sufficiently long interval. Thus every immediate predecessor satisfies the condition. All further inequalities follow by addition along chains. A final subinterval now meets the finite certificate with η=3/16, choosing its beginning after the error contraction and its end far enough to have b(s)<a(F). Earlier endpoints are smaller by the ordering of the ordinary stretch and the initial bound F(S). For predecessors take their fixed late certificates with the same η. This proves permanent order in the bounded h case as well.

### Counting the intervals

Choose an integer m with 2^m≥B. If ordering fails, every sufficiently large j satisfies

    R(2^j) + q([2^j,2^(j+m))) ≥ 1.

Sum up to j=J−m. Each fill below 2^J contributes to at most m interval counts and at most a constant to the R terms, by a geometric series of ratio 2^(−1/4). Hence Q_K(2^J)≥cJ for some c>0 and all sufficiently large J. Monotonicity proves the claimed logarithmic lower bound. In any failing family choose a failing subprefix of least total, completing the dichotomy.

