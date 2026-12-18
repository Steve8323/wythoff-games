# A finite substitution when fills are uniformly sparse

This is a conditional reduction for the actual normal-play XOR game. It concerns the reindexed conjecture in [Sun and Zeilberger, §3](https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y2004_p225.pdf#page=5). It leaves open whether an unordered slice exists. In particular, uniform sparseness below is an extra hypothesis.

Fix any finite list of heaps and vary two additional heaps. A legal move reduces one heap or removes a nonzero vector of nonnegative amounts with XOR zero. Use the full losing pairs (x_n,y_n), ordered by increasing lower coordinate x_n≤y_n, n starting at zero. Their gaps are d_n=y_n−x_n. A **fill** is a gap below a previous maximum. Let q(I) count fills with x_n in an integer interval I and Q(T)=q([0,T)). Assume each strictly smaller fixed prefix is ordered, meaning eventual unit increments of the gaps. This is the hypothesis at a minimal failure.

## Result

Suppose the set of fill starts has upper Banach density zero, that is,

    sup_{|I|=L} q(I) = o(L) as L tends to infinity.               (U)

There is no rate assumption here. The same assumption in ranks suffices since at most L consecutive ranks start in L cells.

1. For this slice, including the case of just **one** fixed heap of arbitrary size,

       x_n=φn+O(1),   d_n=n+O(1),   y_n=φ²n+O(1).

   Only finitely many gaps are permanently missing. Write h for their number. Every other hole is filled within a bounded number of cells of its creation. No residue-coverage hypothesis on the smaller slices is needed.
2. Put a(i)=floor(φi), where φ is the golden ratio, and use shifted ranks i=n+h. For a suitable large integer s and successive boundaries s_{l+1}=a(s_l), s_0=s, the exact fill counts in bands [s_l,s_{l+1}) are

       w M^l v

   for a fixed finite nonnegative integer matrix M, row w and column v. There is also a finite substitution giving the ordered lists of local configurations in the bands.
3. Exactly one of the following growth types occurs.
   * Q is bounded and the slice is ordered.
   * Q(T)=Θ((log T)^m) for a positive integer m. Band counts are eventually quasipolynomial, hence periodic for m=1.
   * Q(T)=Θ(T^α (log T)^(m−1)) with a positive integer m and α=log_φ ρ for a real algebraic integer 1<ρ<φ.

In particular, if Q(T)/log T tends to infinity then **either Q(T)=Ω((log T)²), or there are intervals of unbounded length with at least a fixed positive proportion of fill starts**. Even a total count o(T) does not by itself exclude the second possibility. The finite matrix is an existence result. An a priori bound on its size is not asserted.

**Stronger conclusion for at least two positive fixed heaps, without (U).** In this case Sections 6–7 give some ε>0 depending on the prefix such that

    Q(T)/log T → ∞   implies   Q(T)=Ω((log T)^(1+ε)).

The same holds with one fixed heap if bounded displacement of the lower coordinate and gap is known independently. The proof bounds the number of length-m words that can occur in the actual sequence by a polynomial in m. It does not prove that the superlogarithmic case is impossible.

## 1. Pairing, blockers and counting

For any fixed list of all heaps but one there is exactly one losing last heap. Uniqueness follows by a single reduction. For existence induct on the sum of the fixed heaps. Each reduction of them admits only finitely many source last heaps with a move to the unique losing target, since the last reduction is zero or the XOR of the others. If no last heap were losing, a large enough one would have no losing move. Symmetry gives a pairing of the nonnegative integers. Equal reductions forbid repeated gaps and hence there is at most one diagonal pair. Process the least unused coordinate x by assigning the least unused gap d whose upper cell x+d is free and whose pair cannot move to a loss in a smaller prefix. This is the greedy rule by the single and equal reductions in the same slice.

For an ordered slice put h equal to its final number of holes, δ=1 if there is a diagonal pair and 0 otherwise, and c=1−δ−2h. Write x(i) for the lower endpoint of shifted rank i=n+h, eventually of gap i. Put E_i=x(i)−φi−c. At large i, for k the last ordinary upper index below x(i), counting the two lists gives

    x(i)=i+k+c,   x(k)+k < x(i) < x(k+1)+k+1,
    −1−E_{k+1}/φ ≤ E_i ≤ (−1−E_k)/φ.                           (1)

The last inequalities use integer strictness. Both earlier indices tend to infinity and are strictly smaller than i. Distance to [−1,0] therefore tends to zero by contraction, first bounding all distances by induction and then taking a limsup. In particular every smaller slice has lower coordinate φd+O(1) at large gap d.

For a fixed-prefix reduction of XOR u the two variable reductions in an XOR move are r and r XOR u. The target signed gap changes by v=r−(r XOR u), with |v|≤u. If the target first coordinate is b then r=x−b must be nonnegative and its bits selected by u must equal (u+v)/2. Include also the single fixed-heap move leaving the pair unchanged. Thus there is a fixed constant C such that

* no smaller prefix forbids d>x/φ+C,
* once x≥φd+C, the smaller-prefix test at gap d is periodic in x with fixed period L, a power of two greater than all u.

The second claim follows because all target thresholds and isolated unchanged-pair hits have passed. Increase C for the finitely many small gaps and any reversals of the target pair.

Let A(t),B(t) count lower and upper cells below t, so A(t)+B(t)=t+δ(t), with δ(t) zero or one. Put D(t) equal to one plus the largest gap started below t, initially zero, and H(t)=D(t)−A(t). This counts holes. At a jump starting at x with d>D(x), H increases by the jump size d−D(x). At a fill H decreases by one. Otherwise it is unchanged. At a jump all prior uppers are below x+D(x), so the fresh-gap test gives

    d≤x/φ+O(1),   H(x+1)≤P(x)+O(1),   P(x)=x/φ−A(x).             (2)

Write N=−P. For r=floor(t/φ) and b the first integer with b+A(b)≥t,

    N(t) ≤ max(P(r),H(r))+O(1),
    P(t) ≤ N(b)/φ+O(1)+R(t).                                     (3)

Here R(t) counts starts ≥b ending below t. Indeed at most max(0,D(r)−(t−r)) of the starts below r can end at or above t, by distinctness of the gaps. For the other inequality, B(t)≤A(b)+R(t), A(b)≤t−b+1 and b≥(t−N(b))/φ. Every start counted by R(t) uses a gap <t−b≤A(b)≤D(b), a hole already present at b.

## 2. Local residue estimates and uniform discrepancy

The distinction between old holes and all fills matters. Let M_0=1+max_{0≤t≤T} P(t). By (2) and (3), uniformly through T,

    H(t), |P(t)| ≤ M_0+O(1),   D(t)=t/φ+O(M_0).                   (4)

For any fixed positive constant b_0 and intervals I,I+d inside [0,T), |I|=floor(b_0 M_0), we claim, as M_0 tends to infinity, that every residue l modulo L has

    #{x in I : x≡l, x and x+d are lower cells}
       ≥ κ |I| − C_1 M_0 − o(M_0).                                (5)

Here κ=(2/φ−1−1/8)/L>0 and C_1 is independent of b_0. The little-oh can depend on b_0. More generally, for arbitrary length m tending to infinity the error terms on the right can be taken to be C_1 M_0+o(m).

To prove this write W for the lower-cell indicator and F(t)=t+D(t). The blocks [F(x),F(x+1)) implement the substitution 1→01 and 0→1, apart from jumps, fills, the possible singleton and blocks containing a fill upper endpoint. Indeed the upper endpoint of each nonfill start occurs within its own block, at F(x+1)−2. The block length is at most two plus the jump size.

Fix a sufficiently large depth p. Either exact substituted word at depth p has one-count in each residue within its length divided by 16L of its length divided by φL, uniformly in translation. To see this, the classical pairs (a(i),a(i)+i), i≥0, partition the nonnegative integers by the complementary floor sequences (the counts below t sum to t+1 for t≥1). All gaps there are ordinary, so both exact words occur starting from positive indices. The positive lower word is floor((x+1)/φ)−floor(x/φ). On each residue it is the indicator of an arc of length 1/φ along an irrational rotation of step L/φ. The frequencies converge uniformly in the starting phase, for example by approximating that step by fractions with denominator q and error below 1/q², then dividing into q-blocks whose counts differ from q/φ by a bounded number. Both word lengths tend to infinity.

At each depth through p, the indices whose substituted blocks meet a given interval of length m form an interval J=[a,b) of length at most m inside [0,T), by strict increase and F(t)≥t. By (U), q(J)=o(m) uniformly, including when J is shorter. The sum of jump sizes there is H(b)−H(a)+q(J)≤M_0+O(1)+o(m). The number of fill upper endpoints in [F(a),F(b)) is at most q(J)+H(b). Starts below a end before F(a), and a start at or above b ending below F(b) must use a hole already at b. This bound also works if the image overhangs T. Thus at each depth only O(M_0)+o(m) substitution steps can be defective. Among the top blocks mark the two possibly clipped ones and every block with a defect in its expansion. Each defect charges one top block. Their descendants meeting the interval number O_p(M_0)+o(m), since each expansion at most doubles the current length plus the total jump size at that depth. All constants multiplying M_0 are independent of m. Applying the exact word bound to the rest in each of I and I+d and intersecting on the specified residue proves (5).

Consider a fill d at x with x+d<T. Its delay obeys

    x−φd ≤ C_2 M_0                                                  (6)

for a fixed C_2, when M_0 is large. Otherwise choose b_0 first large enough to have κ b_0>C_1+2 and then choose C_2 sufficiently large. On the interval I of length floor(b_0 M_0) just before x, the gap d was already below D at the beginning by (4), and the periodic test applies everywhere. Take the residue of the actual fill, which must be open. At each opportunity in (5) the upper cell x'+d is free at the lower start x', because it is itself a lower cell. Greediness must use a smaller hole, hence a fill. This contradicts q(I)=o(M_0).

If P were unbounded choose running records T with P(T)=M_0−1 tending to infinity. Each fill counted by R(T) uses d<D(b)=b/φ+O(M_0) and starts by b+O(M_0) by (6). Thus R(T)=o(M_0). Now (3) gives M_0≤M_0/φ+o(M_0)+O(1), impossible. So (4) is uniformly bounded. The general-length version of (5) now gives a uniform bound on x−φd at every fill by the same argument, taking a sufficiently large fixed interval length. At a nonfill, d≥D(x), and every assigned gap is <D(x+1). Together these give the three coordinate estimates.

Only finitely many gaps can be permanently missing since H is bounded and D tends to infinity. Each such gap has a permanent periodic cover. Otherwise (5) far out in an open residue forces more smaller fills than there are smaller gaps. A temporary hole d created at a jump v satisfies d≤v/φ+O(1) by (2). Its fill occurs at x≤φd+O(1), so its age is uniformly bounded.

## 3. Strong ranks and separation

From now on shift ranks i=n+h **in each slice separately**, using its own h, δ and c=1−δ−2h. Write

    A_i=a(i)+c,    B_i=A_i+i,     u_i=φi+c,    v_i=φ²i+c,
    x(i)=A_i+e_i,  d(i)=i+g_i,   y(i)=x(i)+d(i).

Write z(i) for the sorted upper list at shifted rank i. All e_i and g_i are bounded. At late ranks g_i≠0 only at jumps or within bounded distance of an earlier jump that created a temporary hole. The jump sites have upper Banach density zero in ranks, since each creates a hole filled within bounded distance and (U) transfers to ranks by bounded displacement. The same holds for nonzero g. In smaller slices g vanishes eventually.

Use integer cuts T between x(i) and A_i with min(x(i),A_i)<T≤max(x(i),A_i), giving a lower mark of strength |T−u_i|. Upper marks use z(i),B_i,v_i. At each large T the counts below T in the ideal lists sum to T+δ by complementary floors, exactly as in the actual lists. Hence each upper mark at (i,T) corresponds to an opposite lower mark at

    j=T−c−i,    u_j−T=(T−v_i)/φ.                                (7)

Indeed the two first shifted indices at or above T sum to T+1−c for both pairs of lists, so reflecting the interval of disagreement gives this bijection. The new strength is the old one divided by φ. A lower rank is strong if it has a mark of strength greater than τ=φ^(−5)=5φ−8. Every other rank is weak, with −1−τ≤x(i)−u_i≤τ.

Sorting the upper list can move an index by only a bounded distance since y(i)−B_i is bounded and B increases by at least two. Thus z(i)=x(i)+i unless a nearby g is nonzero. In (7), j=φi+O(1). At ordinary sites with z(i)=x(i)+i the upper marks are just the lower marks translated by i with unchanged strengths. Since strengths are uniformly bounded, tracing back a fixed sufficiently large number of steps shows that every strong rank comes from a bounded neighborhood of a nonzero g at one of those depths. At each fixed depth, an interval of length m has ancestors in an interval of length O(m+1), and each ancestor has O(1) descendants. Hence strong ranks have upper Banach density zero. The same proof works for every smaller positive tolerance. Then e_i≠0 itself has upper Banach density zero, since outside those exceptional ranks it requires {φi} arbitrarily close to an integer, and irrational rotation gives uniform frequencies. This last conclusion applies also to ordered predecessors by (1).

For each one-token predecessor J the offset margin must be c_J−c≥3. If Δ=c_J−c≤2, choose m in {1,2} of the parity of Δ. A positive proportion of ranks have a(i)−a(i−1)=m. Avoiding the zero-density errors, at such a rank the main gap is i, the predecessor gap at its shifted rank i−1 is i−1, and both lower entries are ideal. The variable reductions m−Δ and m−Δ+1 are nonnegative and have XOR one, a forbidden move between losses. This also proves the margin within the ordered smaller family. Along a chain of M fixed tokens the margin adds to at least 3M.

Consequently a weak rank cannot jump. All permanent holes are already below the frontier, so D(x(i))≥i. Any candidate gap at least i would require, in a smaller prefix reached by removing M≥1 fixed tokens, a target of positive gap at least i−M. Its lower endpoint is at least

    φ(i−M)+c+3M−1−τ > u_i+τ ≥ x(i)

by (1) and 1+2τ+φ<3. This includes the unchanged-pair move. Thus a jump, which skips the fresh candidate D, needs a strong rank. Every fill and every nonzero g is within a bounded distance of a strong rank by the bounded age.

Fix a constant K≥10 bounding all offsets, fixed token totals, all deviations |e|, |g|, ages, distances just proved, and a threshold after which the conclusions apply to all slices. Increasing K is harmless. Every strong rank j is within 20K of a(k) for some earlier strong rank k. To check this, |y(i)−B_i|≤2K gives |z(i)−B_i|≤2K by sorting, and sorting at i needs at most the 5K neighboring ranks on either side. Formula (7) gives |j−φi|≤3K. If that neighborhood has no nonzero g, a strong output mark requires a strong input mark at i itself. Otherwise a strong input is within 6K of i. These bounds imply the claim.

## 4. The finite substitution

Choose a fixed integer radius R≥10000K, and S=10R. Consecutive strong ranks belong to the same group when their distance is at most S. Each group is maximal for this rule. Group diameters are uniformly bounded, since arbitrarily long groups would give intervals of unbounded length containing at least a 1/S proportion of strong sites asymptotically. This is the point where (U) supplies finiteness even if the number of groups per band diverges.

Choose s large with no strong site within 10S. Such cuts exist by the same density conclusion. Every next cut a(s) has this property as well, since a strong rank near it would have a strong parent within (10S+20K+1)/φ<10S of s. Iterate this observation to obtain the bands. All groups are internal. In successive bands every strong site is within 20K of the image a(k) of a strong site in the preceding band. Images from different groups have distances greater than φS−1 before the 20K enlargement, and hence are still separated by more than S afterwards. No output group can have two input groups as parents. Images respect the order between distinct groups. We do not require any reset at a cut that is only known to be weak at a single rank.

For a group with first center k and last center l record the following finite data.

* The list of strong centers relative to k.
* Throughout [k−R,l+R], the values a(i)−a(k) and the deviations e_i,g_i in every slice.

Since group lengths and deviations are bounded, these records form a finite alphabet. We show that equal records have the same ordered list of output records. This is a statement about occurrences in the actual sequence, so the global bounds proved above are available on both sides.

Suppose the other group begins at k'=k+b and write D_0=a(k')−a(k). Corresponding lower entries in the input differ by D_0 and upper entries by b+D_0. The same is true of the ideal entries. In the output the index translation is D_0. The corresponding **ideal lower** entries differ by b+D_0 across [a(k)−R−100K,a(l)+R+100K], with room for five more sites on both sides. To see this, put f={φk}. Then

    a(a(k)+w) = k+a(k)+floor(φw−f/φ).

A breakpoint as a function of f in (0,1) occurs at f=w+φ(w−m) for some integer m and is read by the input floor difference at k+m−w. Here |m−w−w/φ|≤1. Thus the required input range is contained in [k−R,l+R], since a(l)−a(k)=φ(l−k)+O(1). The extra five sites allow the strength tests at τ to be read from integer floor differences alone, by τ=5φ−8. For example at e_i=1 the strength is 1−{φi}, and at e_i=−1 it is {φi}. Larger absolute errors automatically give strong ranks. Equality to the threshold is impossible at sufficiently large indices.

In that output interval the actual lower deviations also agree in every slice. Each upper mark in the input translates by (b,b+D_0) in index and cut, hence by (D_0,b+D_0) after reflection. Every needed input index is within 3K of j/φ by (7), so sorting with a further 5K neighbors stays in the recorded interval. Applying the correspondence both ways proves the equality. In particular all output strong centers of this group, possibly none, and their partition into groups agree exactly. No strong center from another group enters the interval, by the separation S.

It remains to compare output gaps. Denote the output interval just used by [a(k)−R−100K,a(l)+R+100K]. Start at its left endpoint plus 10K. At that rank and throughout the preceding 5K ranks no temporary hole exists. Any such hole would come from a jump at a strong site within K ranks. There is none by separation and the bound of 20K on output locations. Consequently the already used gaps are precisely the initial segment below that shifted rank with the permanent omissions removed. These omissions are covered. Compare forward up to the right endpoint minus 10K by induction.

At rank i only candidates in [i−K,i+K] need to be compared. Indeed the true gap on each side lies in that range. For an unused test in this range, use the reset and the preceding assignments, or just the last 3K ranks, since d(j)≤j+K. An earlier upper collision also needs only those 3K ranks, since starts increase strictly. The preceding ranks before the reset that this comparison could use are ordinary on both sides. Every smaller-prefix comparison uses its shifted index d+v with |v|≤K. All consulted lower coordinates on both sides differ by the same b+D_0, while the candidate gaps differ by D_0. The signed gap change and the difference of lower coordinates are therefore unchanged. This preserves both the XOR comparison and the unchanged-pair option. The least passing candidate is identical relative to its rank. This proves equality of g throughout the required output records, including their buffers. Smaller slices already have ordinary gaps.

Each record therefore substitutes a definite finite word of records in order. Empty words are allowed. The records of a whole band concatenate in their natural order with no interactions between different parent groups. A fill belongs to the unique group whose centers lie within K of it. More precisely at least one center of that group lies within K and none of any other group does. Its status as a fill is visible from the previous 3K gaps, hence each group's fill count is a fixed nonnegative integer weight. There are no fills close enough to a cut to require attribution across bands. Let M count output records by type in each input column, w list the weights and v count the initial band's records. This proves the exact formula w M^l v.

## 5. Growth

Keep only matrix vertices reachable from v and able to reach a positive weight. Interpret entries as multiplicities of directed edges. With no remaining cycle there are finitely many fills. Since H is bounded, there can then be only finitely many jumps, which gives order.

Otherwise let ρ be the maximum spectral radius of a surviving strongly connected component, and m the largest number of components of radius ρ encountered along a path from v to w. The radius is a real algebraic integer, at least one. If ρ=1 every component containing a cycle is a single directed cycle of unit edges. Indeed a choice between two internal outgoing edges would give two distinct closed walks of the same positive length by repeating each of two return walks to a common length, implying exponential growth. The generating function for paths along any fixed component route with specified entries and exits is a monomial times a product of factors 1/(1−z^p), one per visited cycle of length p. Using a common multiple of all p shows that the coefficients are eventually quasipolynomial. The cumulative number through band N is Θ(N^m), by counting independent loop repetitions on a maximal route and using the same bound on every route.

If ρ>1, the cumulative number through N is Θ(ρ^N N^(m−1)). Here are details to account for periodic components. Within a component of positive radius r, the number of paths between fixed vertices at length n is O(r^n), and is bounded below by a positive constant times r^n at all sufficiently large lengths in its permitted residue modulo the period. This is the irreducible Perron–Frobenius theorem applied to cyclic classes. For the upper bound sum over the finitely many routes. Lengths in components of smaller radius or unused length below N cost geometrically summable factors after division by ρ^N. Allocations of the remaining length across at most m critical components number O((N+1)^(m−1)). For a lower bound fix one maximal route and fixed paths through all other components. Choose the lengths in the first m−1 critical components independently in their allowed residues between N/(4m) and N/(2m). Use the last critical component to reach N within a bounded remainder. The product lower bound gives the stated order. Since (U) implies Q(T)=o(T) and s_l=Θ(φ^l), we have ρ<φ.

Band endpoints in the lower coordinate have size Θ(φ^l) by the displacement bound. Sandwiching a partial band between full bands transfers these cumulative estimates to T. This proves the stated growth types.

## Scope

The argument gives no reason that a component capable of feeding several continuing groups is impossible. That is a remaining branching question. Also, a sequence can have arbitrarily long intervals of positive local density while its total count is small. The proof does not eliminate that possibility. No game slice with an unordered tail is claimed here.

## 6. Without the uniform sparseness assumption

**Further theorem.** Suppose all strictly smaller prefixes are ordered and the present slice satisfies

    x_n=φn+O(1),    d_n=n+O(1).                                    (B)

Then Q(T)/log T tending to infinity implies

    Q(T) = Ω(log T · log log T).                                    (8)

This conclusion does **not** require (U). Condition (B) is automatic for at least two positive fixed heaps. In the one-fixed-heap case the argument also applies if every sufficiently large gap d faces a complete smaller-prefix exclusion once x≥φd+C.

First check this last sufficient condition. Two positive fixed heaps give it by removing one from each. In the resulting smaller slice every sufficiently large d has lower endpoint φd+O(1). Equal reductions of both variable heaps then complete a legal XOR move. At a cut, all holes existed already just after the last jump at v. They were below v/φ+O(1) by (2). Apart from finitely many small gaps, those that can still fill are at least v/φ−O(1) by the exclusion condition. With no jump there are no holes. Therefore R(t) in (3) is uniformly bounded. At a record of P, (3) and (4) bound M_0 by M_0/φ+O(1), giving bounded displacement of x and a uniform upper bound on d_n−n. The exclusion condition supplies its lower bound. This proves (B).

Assume (B) from now on. If Q(T) has positive limiting lower density, (8) follows at once. Otherwise choose Q(T)=o(T) on an unbounded subsequence. Condition (B) bounds H, hence the total permanent omissions h are finite. At its creation a hole d satisfies d=v/φ+O(1) since the skipped gaps lie between D(v) and the chosen gap. At its eventual fill x it satisfies d=x/φ+O(1). Thus temporary ages are bounded. The number of jumps through T on the chosen subsequence is o(T) by the fill count plus bounded H. The same holds for nonzero g up to shifted rank T/4, since such a rank is a jump or close to one. In the fixed-depth proof of Section 3 all ancestors of a sufficiently late rank are earlier ranks. Hence through T/4 the number of strong sites is o(T), for every fixed positive tolerance, and therefore so is the number of nonzero e's. The parity argument still proves the margin, since one only needs a positive proportion of each ideal floor step on these long prefixes.

For completeness each permanent gap here also has a periodic cover. Otherwise, on its open residue in [1,T/8], the ideal lower cells and the translate by the fixed gap have positive proportional intersection by the rotation argument of Section 2. Changing the o(T) exceptional entries cannot remove all these opportunities, which require distinct smaller gaps. This is impossible.

Thus the bounded constants, strong parents, and fill-to-strong distances of Section 3 apply. There is an arbitrarily late cut with no strong site within 10S by subsequence sparseness. Iterate as in Section 4. Groups now need not have uniformly bounded size, but each is finite since groups cannot cross those cuts. Their records still determine their ordered child records, by exactly the same local comparisons over the whole length of each group. Each group has only finitely many children.

If only finitely many records occur, the matrix argument of Section 5 applies. For (8) one need not even exclude rates ρ≥φ. A superlogarithmic count then implies at least quadratic growth in log T.

Otherwise consider the directed graph of records reachable from the first band's finitely many records, with edges for child records. It is infinite and finitely branching. There are simple paths of unbounded length from those roots, since otherwise every vertex would be reachable in bounded distance. By choosing successively a child admitting arbitrarily long extensions without a repeat, we obtain an infinite path of distinct records. At depth l its record occurs in band l by deterministic substitution. This step uses the whole group as the state, so that no arbitrary outside continuation is assumed.

A record with r strong sites has at most C_3^r possibilities for a fixed C_3>1. Its length is at most S(r−1)+2R+1. There are finitely many choices of e,g and of a strong-site bit per rank, and the ideal floor data are determined by steps in {1,2} anchored at the first center. Among the first n distinct records on the path at most O(√n) have r below log(n)/(2 log C_3). Thus the first n bands contain Ω(n log n) strong sites.

Finally, each sufficiently late strong site comes, within a fixed number of backward steps of (7), from a bounded neighborhood of a nonzero g. Each such g is at or within bounded distance after a jump, and each jump creates a hole filled within bounded distance once the last permanent omission has been created. All these maps have bounded multiplicity since each step goes to i/φ+O(1) in reverse or moves a bounded distance. Thus the number of strong ranks through index m is O(1+Q(φm+C_4)) for a fixed C_4. Apply this to the first n bands and use s_n=Θ(φ^n) and monotonicity between consecutive thresholds to get (8).

This leaves the existence of infinite branching configurations and of high-density returns in actual play unresolved.

## 7. A stronger gap in growth via word complexity

In fact, under (B), for some ε>0 depending on the prefix,

    Q(T)/log T → ∞   implies   Q(T)=Ω((log T)^(1+ε)).              (9)

The improvement on (8) uses a bound on the number of records that **actually occur**. Finite-state copying here does not require a reset, since one can include the previous few gap assignments in the data counted. This is only a complexity bound, not an assertion of independent substitution without separating gaps.

Let the letter at i consist of a(i+1)−a(i) and the deviations e_i,g_i of all slices at shifted index i. Let p(m) be the number of different length-m words occurring in the common sufficiently late tail. There is a constant C_5 with

    p(m) ≤ C_5 p(ceil(m/φ)+C_5).                                 (10)

To verify this take an output start j, set k=floor(j/φ), and include the bounded integer j−a(k). Take the input word from k−A through k+ceil(m/φ)+A, where A=1000K. The interval is in the chosen tail except for a bounded number of choices of j. Each such early start contributes at most one extra word per m. Also include the 3K assignments g just before j in the main slice. These extra data have boundedly many possibilities independent of m.

In detail, the input floor steps determine all relative floors there. As in Section 4, the output floors relative to a(j) are determined throughout [j−10K,j+m+10K] by the formula for a(a(k)+w). All breakpoints it needs use shifts w/φ+O(1) from k. In comparing two occurrences with the same data, write b for the difference of the two k's and D_0 for the difference of their a(k)'s. The output indices differ by D_0 and the ideal lower entries by b+D_0. Sorting and reflection (7) therefore give the same e in every slice on [j−5K,j+m+5K], since the needed input indices lie at output index divided by φ up to 3K, and sorting only requires another 5K neighbors. The supplied 3K assignments suffice to start the greedy comparison in Section 4. The real choice on either side lies in [i−K,i+K]. For each candidate in that range, earlier gaps more than 3K ranks back can neither equal it nor cause an upper collision. Every smaller-prefix comparison uses only the just determined lower entries. The common translation cancels, and induction on the m ranks gives identical output g. Smaller slices themselves have g=0. This proves (10) after increasing C_5, since p is nondecreasing by right extension.

For any fixed β with 1/φ<β<1 the new length in (10) is at most βm for all sufficiently large m. Iteration gives p(m)=O(m^θ) for some finite θ≥1, for example any θ≥max(1, log(C_5)/log(1/β)).

A group record with at most r strong sites can be read from a word of length Sr+2R+S+20 starting R sites before its first center. The strong-site tests use relative floors only five indices away, and the first gap of more than S detects the group's end. The recorded deviations and floor differences are already in the word. Thus at most O(r^θ) such records occur. The infinite path in Section 6 must now have at least n/2 of its first n records with at least c n^(1/θ) strong sites, for a small fixed c>0. This gives Ω(n^(1+1/θ)) strong sites in those bands, and the same charge to fills proves (9). With finitely many records, quadratic or faster growth in log T already suffices. A positive lower density of fills likewise suffices.

Thus for a minimal failure with two or more positive fixed heaps, or with (B) for any other reason, no growth strictly between a linear logarithm and every larger fixed power of the logarithm is possible. The exponent obtained this way can be very small. The argument does not rule out the larger growth rates.
