# Isolation of a sharp chain and a quadratic lower bound

Use [the first-chain theorem](origin.md) for normal-play XOR Wythoff. Assume the strictly smaller slices are ordered and the slice in question has bounded displacements

    x_n=φn+O(1),   d_n=n+O(1).

This is automatic with two or more positive fixed heaps by [the displacement argument, §6](../prior/dense.md). Assume the minimum one-token offset margin is **three**. Let Q(T) count returns to skipped gaps at lower coordinates below T.

**Conclusion.** Exactly one of these holds.

1. The gaps eventually increase by one.
2. There are exactly q permanent chains on the late tail for a positive integer q, and

       Q(T) = (q/2) log_φ T + O(1).

   Each chain jumps once every two generations and has the separated profile in [the rate analysis, Sections 3–6](../prior/cycles.md). The proof allows different chains to have opposite parities of active generations. Their centers separate at least proportionally to the rank. This classification requires no assumption on the spacing of active generations or the mean number of returns.
3. Q(T)=Ω((log T)²). In the zero-lower-density case there must then be infinitely many distinct permanent chains, with bounded waiting between successive extractions in generations.

In particular at this sharp margin **one** admissible isolated return profile is necessary for *every* failure with liminf Q(T)/T=0, even with arbitrarily many jumps per band. The result does not prove that any such profile can arise from genuine initial positions, nor does it preclude infinitely many chains.

## 1. Starting data and stable tests

Positive lower density already gives the third growth bound, so suppose liminf Q(T)/T=0. Use the shifted rank i=n+h, a_i=floor(φi), b_i=i+a_i, f_i={φi}, γ=2−φ, A_i=a_i+c, B_i=b_i+c and E_i=x_i−φi−c as in origin.md. Here h counts permanent omissions and c=1−δ−2h with δ the diagonal flag. Use the same sufficiently late intervals with weak separators on both sides, iterating the boundaries by a. The constant K may be enlarged to bound all displacements, all temporary hole ages in ranks and the fixed token count. The guards of width W=1000K persist and in fact widen by a factor φ up to a fixed additive loss, since each strong site has a strong parent within 20K of its inverse image. Thus every fixed-radius calculation at an interior jump eventually fits in the interval, uniformly in the initial late interval. The gaps permute the interval and no temporary hole crosses a guard.

If there is a jump, within five generations the first-chain theorem supplies a first jump j in a generation called A, followed two generations later by the next first jump

    j'=b_j+2,   x_j=A_j+1,   d_j=j+1,   f_j→γ.

There is ordinary play on the left of j. In the intervening generation B, put t=a_j. All ranks through t+3 are ordinary and x_t through x_(t+3) equal B_j plus −1,0,1,3. These facts persist and the convergence of f_j is geometric with a uniform starting bound. The sign of f_j−γ is constant. Throughout A and B, offsets below are measured from A_j and B_j respectively.

At any fixed finite set of offsets from j all smaller-prefix tests stabilize after a uniformly bounded number of generations. For clarity, the only exceptional predecessor gap is j+1, since φ(j+v) tends to an integer modulo one only for v=1. At other shifts the floor is eventually exact by the ordered error estimate. At d=j+1 the phase tends to zero or to one, so only a negative or only a positive unit error is possible, respectively. Such ordered errors propagate in one step by

    negative at d → positive at a_d,
    positive at d → negative at a_d+1.

This follows by cut reflection on the ordinary predecessor tail. The converses hold at these indices for the indicated signs as well. Indeed every late ordered error comes from an opposite earlier one, and each of the two index maps is injective. For d'=j'+1 the next index is b_d on the zero side and b_d+1 on the one side, exactly the two-step maps. Consequently the error flag is unchanged, including when absent. This gives the uniform version of [the predecessor calculation](../prior/cycles.md) needed when starting different chains. Only the tests for the delayed gap j are needed below.

A local rule will exclude extra jumps. At a reset i with no temporary holes, suppose

    E_i ≤ 1/φ−η,      E_(i+1) ≤ 1/φ+o(1)                        (1)

for some fixed η>0. Then i cannot jump sufficiently late. Indeed a fresh gap i+m is blocked only if E_i≥γ+φm−o(1), by origin.md. A jump here would have x_i=A_i+1 and γ+η≤f_i≤1/φ+o(1). Only a sharp one-token predecessor at gap i−1 can block gap i, and its lower entry must be A_i+1 by the same target lower bound and integer rounding. Its entry at i+1 is A_i+5, since the phase stays away from the rounding boundaries. These two entries block all positive odd return offsets and all even ones ≥6. The jump takes gap i+1. Strict increase and f_i+φ+1/φ<3 with fixed slack force x_(i+1)=A_i+2. Gap i there would reuse B_i+2, so the next fresh gap i+2 is taken by the fresh-gap bound. This uses B_i+4, blocking the last possible return. The gap permutation forbids this. Equivalently, in (1) it suffices to know that if the current start is A_i+1 with the stated phase, the next start is A_i+2. Its error is then ≤1/φ+o(1).

## 2. The two complements

Work on arbitrary fixed finite neighborhoods of the leading jump. An actual A start x_(j+r) has offset U_r, and its upper has offset U_r+d_(j+r)−j relative to B_j. Write Y for that set of upper offsets. The increasing B starts after t have offsets V_1,V_2,…, the nonnegative integers outside Y. No earlier A upper interferes, by the reset and the count at B_j−1 in origin.md.

Set z=B_j+t. The B upper at t equals z−1. For s≥1 the B upper offsets from z form

    Z={V_s + d_(t+s)−t}.

By the ordinary prefix through t+3, Z starts with 1,3,6 and all other entries are ≥V_s+4. Counting at the free coordinate z gives x_(j'−2)=z, and the next A starts are its complementary list. Indeed the first shifted upper index at or above z is t+1 and the sum of the first shifted indices at the cut is z+1−c. Also A_(j')=z+3 for late j. Thus an offset u≥1 is a lower entry at or after j' exactly when

    u+3 is outside Z.                                              (2)

Every formula here is local. Taking a fixed radius large enough supplies all the tests on any particular finite offset range.

They give a triangular determination of the actual late local play. Offsets 1,2 occur in A and 3 is absent by the first three Z entries. For u≥4, (2) needs only B offsets ≤u−1. B membership through u−1 needs only A upper offsets there, hence only A lower entries through u−1, since d_(j+r)≥j. The greedy choices at those starts use earlier assignments and the predecessor tests. The same reasoning requires stabilizing the B predecessor tests if one uses this triangular rule to prove full stabilization before checking the profile. We instead compare directly to the proposed ordinary B play in Section 4, which needs only (1).

## 3. An explicit isolated comparison sequence

First consider postponing the return indefinitely. The proposed A lower offsets are U_r^∞=1+a_r for r≥0 and upper offsets Y_r^∞=2+b_r. Let k be the first r≥1 at which gap j can return on this sequence. The offset 1+a_r must avoid the earlier Y^∞ entries and pass the stabilized smaller-prefix tests. A previous rank before j cannot cause an upper collision at this gap. The sharp target at gap j−1 has offset 1 and excludes all positive odd offsets. Offsets 2,4 already use earlier uppers, hence k≥6 if it exists. For now allow k=∞. It suffices to look through the bounded age limit K, using the indefinitely postponed sequence if none passes by then.

For finite k propose gap offsets from j equal to r+1 for r<k, zero for r=k, and r for r>k. Denote these offsets by h_r. For k=∞ use h_r=r+1 throughout. In B propose only ordinary gaps, so Z_s=V_s+s. The following exact identity solves the two complementary lists of this proposal.

    Y_r=U_r+h_r,       U_r=2r+1−#(Y∩[0,r+1]).                      (3)

Indeed V is the nonnegative complement of Y. If s is the count of V entries ≤r+1 then s=r+2−#(Y∩[0,r+1]). At p=r+s+2 there are s entries of Z below p and none equal to p, since V_s≤r+1 and V_(s+1)≥r+2. Thus p is the complement entry of zero-based index r+2. The first two complementary entries are 0,2, so p=U_r+3 as in (2). This proves (3) whenever the lists satisfy the indicated initial entries.

For k=∞ the displayed U^∞ and Y^∞ satisfy (3) by Beatty complementarity, including r=0. With the finite return, (3) has a strictly increasing solution and it satisfies

    U_r=1+a_r for r≤k,       a_r ≤ U_r ≤ 1+a_r for every r.        (4)

To verify this, construct in order, counting only already constructed uppers on the right of (3). Every Y_r is greater than r+1, including Y_k=1+a_k because k≥6. Thus those omitted from the count do not change it later. Through r=k this gives U^∞ unchanged. The delayed Y_k does not collide with earlier entries by its definition. At r>k, regard the delayed upper as a replacement for Y_k^∞. For each already constructed i>k the new upper is earlier than Y_i^∞ by one or two, so lies in [Y_(i−1)^∞,Y_i^∞). Thus at a cut below Y_k^∞ only the replacement can add an entry to the count. At a cut at or above Y_k^∞ the replacement no longer affects the count difference and at most one later entry can add to it. No entry moves to the right. This proves the count is the old count or one larger, giving (4) by induction and placing the next upper in the stated interval. The resulting upper set has no repetitions. The count in (3) rises by at most one per step, so U rises by one or two. Its initial values and those of V,Z now verify the complement calculation.

The count comparison also gives

    V_s^∞ ≤ V_s ≤ V_(s+1)^∞,
    V_1^∞=0,  V_2^∞=1,  V_s^∞=2+a_(s−2) for s≥3.

In A the error at any fixed r≥1 of this proposal is therefore at most

    1−f_r−f_j → 1/φ−f_r < 1/φ.

In B at fixed s≥3 the analogous bound is

    2−φ−f_(s−1)+f_j/φ → 1/φ−f_(s−1) < 1/φ.

Here each arrow describes the upper bound. These are strict with a common positive slack on each fixed finite range. While the A return is still pending, B offsets strictly below the return offset have V=V^∞ and their errors for s≥3 tend to −1−f_(s−2), so they cannot jump even without a bound on the following start.

## 4. Verification against actual play

Induct on the integer offset u. At each step we assert agreement in **all sufficiently late** A and B generations through that offset, including assignments. The required waiting time for a fixed u is bounded uniformly over sufficiently late starting intervals. Passing from a previous B generation to the next A in (2) costs just one two-generation step in the induction. The initial offsets follow from the first-chain data. To make the comparison explicit, the B offsets 0,1,3 correspond to ranks t+1,t+2,t+3. The A offset 1 uses gap j+1, offset 2 cannot return to j because B_j+2 is used, and offset 3 is absent.

* Determine A membership at u≥4 by (2) from B play through u−1. While the hole j is pending, the first passing return is precisely k by the tests and the earlier upper set. If the return is ineligible, the next fresh gap i+1 at rank i is available, since its blocker would require E_i≥γ+φ−o(1)=2−o(1), contrary to (4). No other gap intervenes.
* At a later A start, after this return, there is a reset unless a previous extra jump has occurred, which the induction excludes. We may determine A membership even at u+1 from the previous B information through u−1. In fact u>1+a_k≥10, and V_4=5 with the first four B gaps ordinary by the earlier induction steps. Every B start with offset ≥u must therefore use a gap at least t+5. It cannot contribute to u+4 in Z. The two A memberships agree with the proposal. If a jump were possible, the phase bound in (1) and the proposed next-start error would force the next start to have offset u+1. Since that offset is known to occur, (1) excludes the jump. Thus the gap is ordinary.
* Determine B membership at u directly from Y through u, now known. Before the return offset the negative bound of Section 3 forces ordinary play. At the return offset there is no B lower entry. For u beyond it we can even determine B membership at u+1, because j has been used and every A start at offset ≥u+1 now has upper offset at least u+2. As in the preceding step, the two memberships and (1) force ordinary play.

These checks compare the actual greedy choices and do not assume that choices farther to the right are ordinary. In the temporarily allowed case k=∞, the comparison up through offset 1+a_K already contradicts the age bound. Hence a finite k≤K exists. For every fixed finite radius the proposal is eventually exact throughout that radius in both generations. The waiting time is uniform because the phase convergence is uniform, the constants in (1) have fixed slack on a finite range, the predecessor tests stabilize uniformly as in Section 1, and only finitely many induction steps are used.

In particular there is exactly one jump in any such fixed neighborhood of j, and none in the corresponding neighborhood of t. The return offset is 1+a_k with the arithmetic conditions in [the rate analysis](../prior/cycles.md). No actual-play exception at a fixed later offset can coexist with this first chain.

## 5. A growing interval of isolation

There exist constants p,C such that every jump sufficiently deep in the successive intervals is within C of φ^r times a jump r generations earlier, for some 1≤r≤p. To see this, trace its strong positive mark back by cut reflection. If the upper ancestor at index i has z_i=x_i+i, subtract i from its cut to get an earlier lower mark whose strength is φ times as large. Since strengths are bounded and the initial strength is at least γ−o(1), after a bounded number p of steps one encounters z_i≠x_i+i. Then sorting and the age bound locate a jump within bounded distance of i. Reflections have bounded additive error in rank from multiplication by φ, proving the assertion. The same argument works for **any** strong site using initial strength above φ^(−5). These ancestors are inside the preceding intervals. While tracing, the retained marks are strong, hence far from the weak guards, and sorting and the jump lookup use only O(K) nearby sites as in origin.md.

Number the generations n from a first-chain A generation and write c_n for the corresponding center j or t. These centers satisfy c_(n+1)=φ c_n+O(1). Thus, increasing C if needed, every jump or strong site of relative rank w=i−c_n has a jump ancestor with relative rank w' satisfying

    |w−φ^r w'| ≤ C,      1≤r≤p.                              (5)

Ignore the leading jump at w=0 in A. All other jumps are strictly to the right of the centers, by the first-chain theorem. Write m_n for their least positive relative rank, infinity if absent. Section 4 gives m_n>H uniformly after a bounded number of generations for any fixed large H. Choose H>C+C/(φ−1)+10. Beyond that time plus p every positive jump has a positive ancestor by (5). Thus

    m_n−H ≥ min_(1≤r≤p) φ^r (m_(n−r)−H).

In particular the additional jumps, if any, have distance at least c'φ^n from the centers, with c'>0 uniform for intervals starting sufficiently late. This follows by starting the induction on p consecutive values m_n−H≥1. Strong sites also have an expanding empty region to the right of a fixed neighborhood, by (5).

Here is a precise way to cut off this first chain for subsequent use. Choose a fixed integer D>C+2W+10. In Section 4 choose the isolation radius H much larger still, so that

    H > D+2W+C+10

and H exceeds the bounded rounding loss in all forward iterates of a relative cut as specified below. After waiting the uniform number of generations giving m_n>H, and then another p generations, a cut at c_n+D has no strong site within W. Indeed a site there would require a positive jump ancestor with relative rank below H by (5). If the interval has further jumps to its right, the cut lies inside it. Its forward iterates by a are valid separators. Starting at any such time n their relative positions after v steps are between (D−C₀)φ^v and (D+C₀)φ^v for an absolute C₀, by summing the bounded errors in the center and floor recurrences. Choose D>C₀+2W and H>D+C₀+2W also. Applying (5) with the barrier H or, equivalently, starting the preceding induction with the smaller barrier H_0>C+C/(φ−1)+10 and values at least H−H_0, gives

    m_(n+v) ≥ H_0+(H−H_0)φ^v

provided the preceding p generations already have m>H. Take H−H_0>D+C₀+2W. This places all future additional jumps in the suffix to the right of the cut and keeps the leading chain to its left.

## 6. Iterating the cut

Start with a sufficiently late interval [s,a_s) with weak guards as in origin.md. Its successive intervals are consecutive bands, of starts Θ(φ^n). If no sufficiently late jump occurs, bounded H and the finite number of earlier holes give order. Otherwise begin at a band with a jump.

Extract the first chain and wait as in Section 5. If there are infinitely many further jumps, one must occur within the next p generations, counting the current one. Otherwise the first later additional jump would have no positive ancestor in the previous p generations, impossible by (5). At such a generation choose the separator c_n+D. Its suffix now contains a jump and is itself an isolated interval with the same uniform constants. Repeat on that suffix. Only a bounded number of generations elapses before the next extraction, independently of the number of chains already cut off. We can require at least one generation to elapse in each extraction.

If the procedure stops after q extractions, all sufficiently late jumps are the q isolated chains. Each creates exactly one hole filled in its own generation. Pairwise separations are at least proportional to the current rank, by Section 5 applied at each of the finitely many cuts. Counts per generation repeat every two steps and are bounded. Summing over bands and allowing a partial final band proves Q(T)=(q/2)log_φ T+O(1).

If it never stops, by generation n at least a constant times n chains have begun and persist. The chains already extracted by generation floor(n/2) each contribute at least n/4−O(1) fills through generation n. They are disjoint by the separating cuts. Summing gives Ω(n²) fills, and monotonicity between the band thresholds gives Ω((log T)²). This proves the conclusion.

The outstanding issue is whether the true initial losing pairs can ever produce a surviving first chain or an unlimited succession of these suffixes. A margin larger than three calls for a different argument.

## 7. Only one ordinary arithmetic test for infinitely many chains

The third alternative with zero lower density forces a stronger arithmetic condition. All but finitely many extracted chains approach γ **from below** and have precisely the same delayed return k. The exceptional rounding at shift +1 used in the earlier rate analysis must then be the ordinary one.

Indeed infinitely many distinct extracted chains are pairwise separated at least proportionally to the rank, with a constant allowed to depend on the pair. Each ordered predecessor has only finitely many chains of unit errors. This follows directly from the injective one-step propagation in Section 1. Every sufficiently late error traces back to an earlier error, and there are only finitely many starting errors. Also any fixed error chain has O(1) errors per band, since its indices increase by a factor tending to φ. If a jump chain encounters an error at d=j+1 it does so persistently on its late tail. Thus only finitely many jump chains can do this for any of the finitely many predecessors. Otherwise take arbitrarily many of them, restrict to one parity of A generations, and compare at a common late band. Their distinct error sites would violate that uniform bound per band.

For a remaining chain approaching from above, the sharp one-token predecessor at gap j+1 would have offset 5, and the one at j−1 has offset 1. This blocks all even return offsets ≥6 and all positive odd offsets. Earlier uppers use offsets 2 and 4. Thus such a chain cannot return. From below, the j+1 target has offset Δ+1 for a predecessor of margin Δ. The other shifts have their ordinary limits. Hence the common test for the delay is the following.

* For each nonempty reduction to a smaller prefix J write Δ=c_J−c and let w be the XOR of reductions. For each submask s of w put v=2s−w. The target lower offset is

      H_v = Δ+1                 if v=1,
      H_v = Δ+2+a_(v−1)         otherwise.

* A proposed return offset u is blocked if u=Δ for any single-fixed-heap reduction, or if for one of these tests u≥H_v and ((u−H_v) AND w)=s.
* In increasing order of r≥1 take u=1+a_r. Require u even, outside the set of 2+b_i for i≥0, and unblocked. The first success fixes k=r for all these chains.

This is a finite existence test. By [the packet identity in Section 8](../prior/cycles.md), the even collision-free offsets are 2 ceil(R φ³) for R=1,2,… . Beyond all thresholds and singleton hits the remaining tests are periodic with period a power of two larger than all w. Every even residue occurs arbitrarily late among those candidates by irrational rotation. Thus a failed test at all initial candidates and all eventual even residues excludes infinitely many chains in the zero-lower-density regime. The test uses only smaller-prefix offsets, since c=min_J c_J−3 over one-token predecessors at the sharp margin.
