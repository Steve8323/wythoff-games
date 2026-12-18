# Logarithmically many returns force a finite repetition

This is a proof draft for the **actual** normal-play XOR game. It uses the [offset and certificate argument](../background/theorem.md), the [weighted sparsity estimates](sparse.md) and the cut correspondence in [the lower-coordinate test](rigidity.md). There is no bound on the number or size of fixed heaps. As in a minimal-counterexample argument, all strictly smaller prefixes are assumed ordered.

## Result

Use full losing pairs, ordered by their smaller coordinate x, including all the small pairs. Count a return, also called a fill, whenever the gap is less than a previously used gap. Write Q(T) for the number with x<T. Set a(i)=floor(φi), where φ is the golden ratio.

**Trichotomy.** Exactly one alternative holds.

1. The gaps eventually increase by one.
2. For some positive rationals p and r,

       Q(T) = p log_φ T + O(1),
       E(m) = r (log_φ m)² + O(log m).

   Moreover, for some integer s sufficiently large, the **exact counts** of fills in the successive shifted-rank intervals [s,a(s)), [a(s),a(a(s))), … are periodic. The deviations of both coordinates and of the gap from their linear predictions are bounded. A finite repeating configuration forces the entire continuation.
3. Q(T)/log T tends to infinity.

In case 2, h is the finite number of permanently omitted gaps, δ indicates the presence of gap zero, c=1−δ−2h, and E(m) counts smaller coordinates different from a(n+h)+c at zero-based ranks n<m. In case 1 take the same convention. The counts there are bounded for Q and O(log m) for E.

In particular an unbounded Q with finite lower limit of Q(T)/log T **cannot have irregularly growing bursts**. A bounded number of returns per multiplicative interval is a conclusion, not an additional assumption. The proof does not eliminate a repeating configuration in the actual game, nor does it bound the dense case 3.

## 1. Local data at a cut

Assume liminf Q(T)/log T is finite. The [weighted estimates](sparse.md) give finite h, permanent covers of the omitted gaps, and margin c_J−c≥3 for every one-token predecessor J. Sum these margins along a chain of M removed fixed tokens to obtain at least 3M. Every smaller slice has the analogous data by order. We use the shifted index i=n+h **separately** in each slice, and write

    A_i=a(i)+c,     B_i=A_i+i,
    x_i=A_i+e_i,    d_i=i+g_i,    y_i=x_i+d_i.

Here e_i is an integer, unlike the real centered error in the weighted estimates. Let z_i be the upper coordinates sorted by size, also with shifted indices. A lower mark is an integer cut T between x_i and A_i, with the convention min(x_i,A_i)<T≤max(x_i,A_i), and strength |T−φi−c|. Upper marks use z_i,B_i and φ²i+c. Call a rank strong if any lower mark has strength greater than

    τ = φ^(−5) = 5φ−8.

Otherwise −1−τ≤x_i−φi−c≤τ. We call these ranks weak and include exact agreements. All late ranks of every strict predecessor are weak, since its real error approaches [−1,0]. At a weak rank in the main slice the candidate gap i cannot hit a smaller prefix. A removal of M≥1 fixed tokens changes the signed gap by at most M and the target lower coordinate is at least φ(i−M)+c+3M−1−τ, which exceeds x_i. This also covers the unchanged-pair option. Here 1+2τ+φ<3. The same argument works for any candidate gap ≥i. Thus only a strong rank can jump, once the permanent gaps are below the frontier.

We record two exact facts.

**Cut reflection.** At large T, counts in the two actual lists add to T+δ, as do counts in the two ideal lists. Equivalently the sum of the first two shifted indices with coordinates ≥T is T+1−c. Reflection of the interval between actual and ideal counts identifies the upper mark at (i,T) with the opposite lower mark at

    j = T−c−i,       φj+c−T = (T−φ²i−c)/φ.

Thus the strength is divided by φ. In particular an ordinary isolated rank with z_i=x_i+i sends each of its marks to one of smaller strength. It cannot turn weak marks into strong ones.

**Exact intervals.** Use bands [s,t) with t=a(s). Say that the band has clean ends of width W if the first and last W ranks agree with the ideal pairs in every slice. Also require that in each slice its gaps permute [s,t), with the earlier gaps precisely the nonnegative integers below s except for the permanent holes. The latter are already covered. Put u=a(t). The upper entries of [s,t) determine the lower entries in [t,u) by taking the complement in the integer interval [A_t,A_u). Indeed

    A_t=B_s−1,       A_u=B_t−1

by the identity a(a(s))=a(s)+s−1. Earlier upper entries are <A_t since both their starts and gaps are smaller than at s. The last upper in the current band is B_(t−1)≤B_t−2. Exactly (t−h)+(s−h)−δ=A_t distinct assigned cells lie below A_t, counting all lower entries so far and all earlier upper entries before the band. The band uppers are ≥B_s. Thus A_t itself is free and is the next lower. Every future gap is ≥t, so future uppers are ≥B_t. The number of remaining cells is exactly u−t by the ideal count. In particular there is no unknown boundary condition in this complement operation. Equivalently the initial t lower ranks in shifted notation have already processed all lower cells before A_t. At the start of a repetition one may check x_t=A_t directly. The same conclusion for the next cut follows because A_u itself is free.

If the band is clean near each end, the complement gives agreement of the next lower list near both ends, out to width φW−O(K) when all deviations in the input are bounded by K. This follows either by comparing the upper sets or by cut reflection, since |j−φi|=O(K) for each mark. A weak ordinary segment at a reset frontier (no temporary holes) assigns successive gaps, by the strict margin. This explains why no distant boundary needs to be specified.

## 2. Good scales and the size of a neighborhood

Here are details for obtaining uniform constants even when the initial hypothesis controls only a lower limit. Put λ=φ^(1/8). Count fills q_i at x in [φ^i,φ^(i+1)), i≥0. There are arbitrarily large N with sum of q_i for 0≤i≤N bounded by C(N+1), for a fixed C. For each such N set

    W_i = 1 + sum_(j=0)^N λ^(−|i−j|) q_j.

The sum over i=0,…,N is O(N+1). For some fixed B at least three quarters of indices have W_i≤B. Call them good. Omit a fixed number of indices at each end to allow the fixed enlargements below. For any fixed L we can find arbitrarily late blocks of L consecutive indices with at least L/2 good indices, by averaging over disjoint blocks. Throughout any fixed such block containing a good index all W are bounded, possibly in terms of L.

Here and below use integer band starts s_i comparable to φ^i, for example within factors 1/2 and 3, with s_(i+1)=a(s_i). At any good index i the following constants are independent of L and the locations.

* The deviations |e|, |g|, the hole count, and the ages of temporary holes are bounded throughout this band and any required fixed-factor enlargement. Age is measured in ranks since the gap was first skipped. Each event of g≠0 is at bounded distance from a strong rank. There are only a bounded number of strong ranks.
* At band i+l before the end of the block (and with a fixed final margin before N), all the bounds in the preceding bullet **except the count of strong ranks** hold with

      K_l = ceil(C₀ λ^l)

  for a constant C₀ independent of L. The same estimates cover one neighboring band on either side, adjusting C₀.

To justify these assertions, at a good index the weighted input R(X) of [the sparsity argument](sparse.md) is bounded at every X within any fixed factors of φ^i. The past weights there decay as φ^(−j/4), faster than λ^(−j). Round up to a dyadic scale with the needed fixed enlargement. That argument gives the first bullet, including boundedly many strong ranks by the fixed-depth contraction with tolerance τ. The same applies to the strict predecessors by order. In enlarged ranges of fixed factors all index and coordinate scales agree up to constants, since n≤x_n≤2n for unshifted ranks.

For the forward estimates, R and the number of fills in a fixed enlargement at distance l are O(λ^l), because W_(i+l)≤λ^l W_i. At a jump the post-jump hole count is O(1+R) by inequality (C) there and the jump estimate. Stop immediately after the last jump in the enlargement. The total jump size is at most this bound plus the fill count. Between jumps the hole count never increases, so it too is O(λ^l), starting from its bound at i. The counting inequalities then bound the two endpoint count discrepancies and D(x)−x/φ by O(λ^l). The local substitution estimate (D) applies with error O(λ^l), since it uses fixed depth and counts only jumps, their sizes, fills and their upper endpoints within fixed enlargements. Enlarge C₀ to include the finite number of earlier scales needed at the start.

For clarity, a hole created at coordinate v has d≤v/φ+C'. If still temporary at x and x−v exceeds a sufficiently large multiple of λ^l, apply (D) on an interval of length C''λ^l immediately preceding x and on its translate by d. The periodic test already applies there. There is an open residue since the gap is eventually filled. Every simultaneous lower endpoint forces a fill of a smaller hole. This exceeds the local fill count for sufficiently large C''. The same reasoning with x−φd bounds the delay of an actual fill, using D and the count estimates to ensure d was below the frontier at the start of the interval. Thus |g| and the age are bounded as asserted. If g≠0 there is either a jump now, or a temporary hole at the cut, including at a fill. Its creation was a jump at a strong rank. No power of the possibly large number of strong ranks is needed. All uses of these estimates are for fixed L and sufficiently late blocks, so the intervals used are much shorter than the underlying coordinates.

**Choosing clean cuts.** For fixed L, all bounds, including counts of strong ranks per band, are finite uniformly in arbitrarily late such blocks, using W≤Bλ^L. The proportion of wrong lower entries tends to zero there. Indeed for any fixed ε>0 the fixed-depth contraction in [the weighted estimates](sparse.md) bounds the number outside the real error band [−1−ε,ε] by a constant depending on L,ε. Any remaining error requires the fractional part of φi to be within ε of an integer. Irrational rotation gives the conclusion on taking ε to zero. Gap exceptions also have density zero, and all predecessors have the same properties. Thus for any fixed guard width G we can choose s at the first index b of the block between φ^b and 2φ^b such that **all** its successive cuts through the block have agreement for G ranks on either side in every slice. Each fixed iterate of a is strictly increasing, hence the excluded starting choices number o(φ^b). Take G larger than every temporary-hole age and displacement on this finite block. No temporary hole crosses any cut. Indeed after its creation g≠0 at that jump, and its age is bounded. The earlier gaps must therefore be the initial segment with exactly the h omissions. This proves the clean-band properties simultaneously.

## 3. The finite record and why it can repeat

For an integer radius R record the strong ranks of the main slice in order, without their absolute positions. For each strong center k retain

* at every |v|≤R, the integers a(k+v)−a(k), and the deviations e and g at k+v in **every** slice, including the main one,
* the distance to the next strong center if ≤R, and a common symbol for every larger distance.

Equivalently record all pairwise distances truncated in this way. Do not include any distance to the band ends. Use guards wider than the record. At good bands, fixed R gives only finitely many records by Section 2.

We prove a one-step copying property. Consider a **source** band and its actual successor in the finite block, and a later **copy** band with the same record. The location and all the weak errors away from the windows may differ. Suppose the input of each has ideal guards of width at least R, has displacement bounds K, and every nonzero g is within K of a strong center, with gaps permuting the band. Include in K the source successor's bounds, the fixed heap total, all absolute offsets and a fixed constant. The source successor has wide ideal guards. The copy band's earlier omissions must be exactly the already covered permanent holes. Work sufficiently late that the strict predecessors have ordered gaps, all their ranks are weak, and all possible target gaps tested nearby are positive and on these tails.

For an absolute constant C₁ sufficiently large, the next copy band has the same record as the source successor at any positive integer radius

    R' ≤ φ R − C₁ K,

provided R and R' are both sufficiently large multiples of K. Its first and last R' ranks are ideal. Its deviations agree in the recorded regions and are weak and ordinary elsewhere. The conclusion about displacement and proximity of nonzero g to a strong center transfers with the **source successor's own bounds**, increased to at least one. Counts of fills and the sum of |z_i−B_i|−|x_i−A_i| across the successor band also transfer. The source does not need any bound on the number of centers for this step.

Here are the details. In the estimates below an absolute constant times K is always sufficient. For instance one may take the following successive buffers. A displacement K moves an upper coordinate by ≤2K, changes its sorted index by ≤4K, and any upper mark (i,T) then has |T−φ²i−c|≤2K+1. Thus |j−φi|≤3K in cut reflection. The sorted bound follows also from sorting numbers individually within 2K of the increasing ideal list. Sorting at i can be done from the sublist within 5K of i, since all earlier and later items outside that range must be on the indicated side. For a comparison on a patch, take R,R'≥1000K and C₁=1000. The guards at the source can always be chosen wider.

**Floor data.** Suppose k corresponds to k'=k+b in the copy and let d=a(k')−a(k). Throughout the radius R the corresponding ideal lower entries differ by d, and uppers by b+d. At the next scale the centers of these windows are a(k) and a(k'), and their ideal lower entries differ by b+d throughout radius φR−10. To see this write f={φk}. Then

    a(a(k)+w) = k+a(k)+floor(φw−f/φ).

Each discontinuity in f∈(0,1) on the right is f=w+φ(w−m) for an integer m with |m−w|≤|w|/φ+1. It is a breakpoint read by a(k+m−w)−a(k). The same reasoning allows a fixed additional margin of 10 to test the thresholds ±τ since τ=5φ−8. Equivalently the tests at an output index v use floors at indices v±5. At sufficiently large indices equality to the threshold is impossible. Thus these tests require no real number stored to infinite precision.

**Lower coordinates of the successor.** In each input window, sorting and reflecting marks gives identical successor e's within radius φR−30K of a(k), translated by d. Indeed a sorted upper mark translates by (b,b+d) in index and cut, so its reflected mark translates by (d,b+d). The floor calculation gives precisely the same signed displacement. Every mark in the smaller output window is accounted for by the inverse relation |i−j/φ|≤3K. The same holds in all strict predecessors. The clean guards give ideal successor lower coordinates to at least this retained width at both ends, using |a(s)−φs|<1.

Every strong successor center is within 20K of a(k) for some strong input k. Otherwise all nearby input gaps are ordinary, z_i=x_i+i at the required indices, and weak marks contract. This applies on **both** sides before making any claims about successor gaps. It gives a well-defined ordered correspondence of the successor strong centers. For detail, assign each to the first k whose image a(k) is within 20K. Possible competing images have input distance ≤41K, so the truncated distance and floor data resolve all ties and ensure the same translations in the small ownership neighborhoods. More generally, for any two input centers at distance ≤R, the relative positions of their images are exact. Greater input distances give image distances >φR−1. Hence successor distances up to R' are recorded correctly and every needed window of radius R' around a successor center is contained in a known translated interval with margin ≥900K. Farther input centers cannot produce a new close neighbor. Large output windows need only match individually, even when they overlap. Every exceptional g in such a window has a successor strong center within K. Its parent is within (R′+41K+1)/φ<R of the window parent, so its translation agrees there as well.

**Verifying gaps without an assumption on the unknown future.** On the successor copy propose the source values of g at every translated exceptional site and zero elsewhere. Every exception in the source is within K of a successor strong center by hypothesis. All these sites and their 100K neighborhoods are consistently translated. The proposed gaps permute the band. For each possible gap j, only ranks within K of j can use it. If any is exceptional this entire test is copied from the source, and otherwise the identity assigns it once. No exception is at an edge. This argument also shows that the set of nonzero g's has the asserted proximity and displacement bounds.

Check the greedy rule in order, using this proposed permutation. All gaps below the beginning of the band have been used or are permanently covered. All other gaps less than i−K have already been used before rank i. To check the chosen gap and each unused smaller candidate one therefore need only inspect [i−K,i+K] and the recent assignments. A candidate gap d in this range cannot hit a previous upper from a rank j<i−3K. In this band x_j<x_i and d_j≤j+K<d there. Previous bands have strictly smaller gaps than any candidate still in the band. Likewise deciding which gaps are unused requires only the last 3K ranks. All smaller-prefix options consult predecessor lower entries at gap d+v with |v|≤K, including v=0 for an unchanged-pair move. The deviations, floor differences and changes of gap are identical near a matched strong center. The XOR test uses the **difference** of the two lower coordinates and the signed gap change, so the common translation cancels. Consequently the entire greedy check within 10K of any successor strong site is identical. Away from those neighborhoods the gap i is the least available apart from permanently covered gaps. It is free of earlier upper collisions, and the weak-rank margin excludes every smaller-prefix option. This proves the proposed continuation from the actual rules, even if the skipped regions contain many weak discrepancies. The lower coordinates just used really are the least unused cells by the complement construction. This is an induction on the ranks of the new band.

The new band now has all the claimed properties. Fills are locally recognizable by the earlier gaps in the last 3K ranks. The sorted sums differ from their ordinary values only within 5K of a nonzero g. Everywhere else z_i=x_i+i so the summand is zero. They too are copied exactly. This proves the one-step property.

## 4. Closing a loop

Use K=C₂λ^l rounded up at step l after a good index, with C₂ absorbing K_(l+1) and all constants above. Choose a single R₀ so large that the recursion

    R_(l+1) = floor(φ R_l − 1000 ceil(C₂λ^l))

satisfies R_l≥1000 ceil(C₂λ^l) and R_l≥R₀ for all l. This is possible because the discounted losses sum to a finite constant after division by φ^(l+1), and λ<φ. More explicitly take R₀ greater than four times that summed loss and greater than 4000(C₂+1). Then R_l≥(3/4)φ^l R₀ for l≥1.

The number of possible good records of radius R₀ is a finite number F independent of L. Now choose L>2F+4 and the simultaneous clean guards in Section 2 wider than every R_l and bound needed for these L steps. Two good bands have identical records. Call them i and i+p₀. Use the first as source and the second as copy. The entire p₀-step source segment is known. Apply the one-step result from l=0 through p₀−1. This forces the same segment starting at the second band, including the record at its end. At the endpoint discard the extra radii down to R₀. The small bounds there hold again because the source endpoint was good, and hence the argument can be iterated forever. At each iteration the source stays the **same finite segment**. In particular no hypothesis on the costs of the unobserved future is used.

This also describes a finite sufficient witness for repetition. One needs certified ordered predecessors, permanent covers, clean cuts, a finite segment with matching end records, and bounds on its observed displacement and distances of exceptional gaps from strong centers sufficient for the displayed radius inequalities. The actual period need not be remotely practical to find. One may check the margins on the ordered predecessor tails by their finite certificates with a tolerance below τ. This is not a termination proof for arbitrary inputs.

## 5. Counting the repeated events

Band starts grow as Θ(φ^l), since a(s)=φs+O(1) and the initial s is large. Each repeated band has the same fill count as its template, and uniformly bounded displacements. Its lower-coordinate cutoffs are also Θ(φ^l). If a period contains f fills then

    Q(T) = (f/p₀) log_φ T + O(1).

Zero fills per period give order, since a jump in a permutation of an interval necessarily entails a fill.

Let M_l be the total number of lower marks in band l. By the exact interval correspondence,

    M_(l+1)−M_l = sum over band l of (|z_i−B_i|−|x_i−A_i|).

The integer on the right is periodic by the one-step argument, including the first band of each new period by the good record. Its mean μ is rational and nonnegative since M_l≥0. Thus M_l=μl+O(1). Each weak rank contributes at most one mark, and each band has only boundedly many strong ranks of bounded displacement by the repetition. The number of wrong lower entries in each band is M_l+O(1). Summing and including a possible partial band yields

    E(m) = (μ/2)(log_φ m)² + O(log m).

If f>0 then μ>0 by [the logarithm-squared test](rigidity.md), since the margin was established above. This proves the trichotomy.

## A check on the scale of the constants

The [seeded example](travelling.md) has a two-generation repetition. In generation 2l the seven-site table contributes five wrong lower entries and there are 5+4l separate neutral changes. In generation 2l+1 the ten-site table contributes eight wrong lower entries and there are the same 5+4l companions. Each pair of generations creates four new surviving neutral changes. Summing to generation log_φ m+O(1) gives

    Q(T) = (1/2) log_φ T + O(1),
    E(m) = (log_φ m)² + O(log m).

Equivalently the absolute upper and lower displacements in the seven-site table sum to 9 and 5 respectively after sorting. The difference 4 once every two generations gives μ=2. This is a sharp example for the local rule with a prescribed seed. It does not establish that the genuine game can start such a repetition.

## 6. Exact locations, beyond counts

There is a further consequence in case 2. After finitely many exceptions, the zero-based ranks of **all fills** form a finite union of sequences satisfying an explicit second-order affine recurrence. The same holds for jumps and for ranks with g≠0. In each sequence the gap and the lower coordinate satisfy recurrences with the same linear coefficients, possibly different constants. In particular an irregular spacing of the individual events cannot be concealed by a regular count.

Use the repeated p₀-band template. Give the strong centers in each band their ordinal numbers from the left. Each center in the next band has a particular parent in the current band chosen as in Section 3. This parent number and the integer w in j=a(k)+w are the same at every repetition. Also

    [  j   ]   [ 0  1 ] [  k   ]   [ w ]
    [ a(j) ] = [ 1  1 ] [ a(k) ] + [ v ],

where v=floor(φw−{φk}/φ) is fixed by the floor data. This holds at every step of the template, including its return to the first band. The parent maps are fixed even if the distances between far groups grow.

Over one period each center label of a specified band phase has a unique earlier label of the same phase. This is a function on a finite set. Every backward chain enters a cycle after a bounded number of steps. In fact the parent map at each step is nondecreasing. For a child j the first eligible parent is the first k with a(k)≥j−20K, since some eligible k exists. The composite over p₀ steps is nondecreasing on a finite chain, so its only cycles are fixed points. Thus take P=p₀. Restrict to a phase modulo P. For a label on a cycle, its two-coordinate vector therefore advances by a fixed affine map with matrix F^P, where F is the displayed matrix. For a label off a cycle, its sequence is a fixed affine image of a cycle sequence a bounded number of bands earlier. Ranks of fills, jumps and g≠0 in that phase are at fixed offsets from such centers by the copying property. Their gaps and lower coordinates use only fixed recorded offsets as well.

By the characteristic equation of F^P, each scalar sequence z so obtained satisfies

    z_(m+2) = L_P z_(m+1) − (−1)^P z_m + C,

where L_P=tr(F^P)=φ^P+(−1/φ)^P is the Lucas number and C is an integer depending on the sequence. Indeed substitution of the affine update cancels the entire variable part and leaves a constant. The finite shift back to unshifted ranks only changes C. This proves the claim. In the artificial example the delayed gaps j obey j_(m+2)=3j_(m+1)−j_m+1.
