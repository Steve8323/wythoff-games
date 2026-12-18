# A suffix contraction at immediate margin four

**Claim.** Use the normal XOR game with all strict predecessors ordered, bounded lower and gap displacements, minimum immediate offset margin four, and at most two simultaneously open temporary holes at all sufficiently late ranks. Put U=limsup (x_i−φi−c) in shifted notation. If

    U < φ²(2φ−1)−2 = 3.854101966…,

the slice is ordered. There is no density assumption. This leaves the endpoint and larger U open in this argument.

Use [the definitions and counting bounds in the two-hole argument](two.md), with the margin now four. A full run is a maximal stretch of d_i=i+2. Its first rank r satisfies E_r≥3−o(1), where E_i=x_i−φi−c. All full runs have bounded lengths, since the two holes present just after r cannot fill during the run and all temporary ages are bounded. Denote by L the limsup of the negative lower strengths (−1−E_i)_+. We have L≤(U+2)/φ in the nontrivial case U≥3. If U<3 the claim follows at once from the [one-hole obstruction](origin.md).

Fix a sufficiently small ε>0 and put

    P=2φ−ε,     N=φ(P−2)=2−φε,     H=φN=2φ−φ²ε.

In particular φP>φ+L, H>3 and P>3. We call a positive lower mark of strength at least P high.

## 1. Full runs and their parents

Every full run of length at least two has a high lower witness at its first or second rank. To check this, let the run start at r and suppose E_r,E_(r+1)<P. The skipped fresh gap d=r+1 was blocked. With A=floor(φd)+c, we have

    3−φ−o(1) ≤ x_r−φd−c < φ−ε.

Thus x_r=A+2 and γ+ε≤{φd}≤1/φ+o(1), with γ=2−φ. Only a one-token predecessor of margin four at gap d−1 can block. Its lower entries at d−1,d+1 are A+2,A+6. The first is forced by the target bound and integrality, the second by the ordered phase. They block all even offsets ≥2 and odd offsets ≥7 from A for the return of d. The upper at the jump uses offset 3 relative to A+d. Also x_(r+1)=A+3, since A+4 would give E_(r+1)≥4−1/φ−o(1)>P. A second full assignment uses upper offset 5. The temporary gap could never return. This proves the claim. Moreover a full run of length one with both E_r,E_(r+1)<P necessarily has x_(r+1)=x_r+1. Its next assignment fills an older hole with gap ≤r, since d at that start would collide with the upper at r. Hence

    z_r ≤ x_r+r+1.                                             (1)

Indeed include all earlier ranks and this older fill in the count.

Trace any high lower mark backwards by cut reflection. Its negative sorted upper ancestor at some i has strength ≥φP>φ+L. Thus z_i<x_(i−1)+i at all sufficiently late occurrences. With s=i−2 the counting argument of [two.md, Section 3](two.md) gives

    d_s=i,    z_i≥x_s+i,     −1−E_s≥N.

Both outstanding smaller gaps are filled at ranks after s with upper entries ≤z_i. Call this full run the parent and s a negative witness. A parent is called productive. It has length at least two and its negative witness is strictly after its own high witness, since E_r≥3−o(1) at its first rank r and E_(r+1)≥E_r+1−φ.

Write f for the first fill after this run, so the run ends at f−1. For i<l≤f+1 we have

    z_l ≤ x_(l−2)+l.                                           (2)

Through l−2 all gaps are ≤l. The two smaller gaps just identified are filled at or beyond f, later than l−2, and their entries are ≤z_i<z_l. Counting these as well proves (2). Hence no positive upper mark of strength H can occur there, since U−2φ<H.

Opposite signs preserve their strict rank order under reflection, in either direction, as in [origin.md](origin.md). In a productive run choose one high witness at its first or second rank, followed by its negative witness. In the preceding upper list they give a negative mark of strength ≥φP at i in the sense above and then a positive mark of strength ≥H at some index l>i. By (2) this latter index must be greater than f+1. Any high lower mark following the negative witness in the current list now requires a negative upper mark at i'>l. Its parent, containing i'−2, must be strictly later than the first parent.

It follows that the productive runs have distinct strictly ordered productive parents. The parent indices are the child indices divided by φ up to bounded error, by reflection and bounded run lengths. Their count C(X) through X therefore satisfies C(X)≤C(X/φ+O(1))+O(1), so C(X)=O(log X). Each such parent accounts for only boundedly many high ranks by the same location estimate. Thus there are O(log X) high ranks and O(log X) full runs of length at least two.

## 2. Obtaining sparse cuts without a density assumption

This section only establishes Q(X)=O((log X)²) so the weak separators of origin.md can be used. It can be skipped if liminf Q(X)/X=0 is given.

Except on O(log X) ranks through X, start with upper bounds u=P and l=5 on the positive and negative lower strengths. We may replace these bounds any fixed number of times by

    u' = 1+l/φ,             l'=(u+1)/φ.                        (3)

The exception counts remain O(log X), with constants allowed to depend on the number of steps. To verify the negative bound, z_i≤x_i+i+1 unless d_i=i+2, since every earlier gap is at most i+1. Exclude the long full runs and the bounded neighborhoods of high ranks, then (1) handles the singletons. To verify the positive bound, z_i≥x_(i−1)+i unless d_(i−2)=i, by counting the smaller gaps. A full run of length one there has E_(i−2)≥3−o(1), giving no upper negative mark since z_i≥x_(i−2)+i. Long runs are exceptional. In each estimate reflect the resulting upper marks. Boundedly many marks per site and the location φi+O(1) preserve the stated exception count. Iterating (3) gives bounds u<2.3 and l<2.2 after finitely many steps, since their limits are √5 and 2. Thus **all** full runs, including singletons, occupy only O(log X) ranks through X.

The remaining disjoint packets use one hole from a reset through its fill. All other nonordinary ranks are within bounded distance of full runs. Indeed, consecutive one-hole stretches before and after a full run each have length bounded by the maximum hole age unless separated by a reset. We explain the one-hole count in the presence of O(log X) exceptional sites to avoid any dependence on preselected cuts.

Use positive witnesses of strength at least p=φ−1/100 and negative witnesses of strength at least n=φ(p−1). The [one-hole proof](origin.md) applies whenever the relevant bounded neighborhoods avoid the exceptional sites. Specifically, a one-hole packet has a positive witness at the start or next rank by the parity argument there. Its negative upper ancestor has strength ≥φp>2.2, so lies at or after the insertion of a delayed endpoint inside a one-hole packet. Its preceding rank there is a negative witness of strength ≥n and follows that packet's positive witness. The negative witness reflects back to a positive upper mark of strength ≥φn>1.58. Such a mark cannot occur after the insertion in the same packet, since the upper positive strength there is at most 2.3−φ. The strict ordering argument of Section 1 therefore gives distinct ordered productive one-hole parents, wherever these comparisons avoid exceptions. For this injection it is unnecessary to locate the intervening positive mark in a particular packet. It suffices that the later negative upper cannot be from that same packet.

More formally, mark as productive the one-hole parents of positive witnesses for which the parent insertion and negative witness conclusions just given hold. Only O(log X) child packets through X fail these tests, since a failure requires a bounded neighborhood of an exceptional site at the child or its reflected parent. Any fixed number of such inverse or forward tests preserves the O(log X) count. For each productive packet choose one negative witness so supplied. In applying the ordered injection, discard a productive packet if its own parent test fails or if its negative witness reflects to a neighborhood of an exceptional site. These discards again cost O(log X). For two retained productive packets, the first one's positive and negative witnesses and the second one's positive witness occur in that order. Their reflected marks have respective signs negative, positive, negative, forcing distinct ordered parents. Consequently the productive count C₁(X) satisfies

    C₁(X) ≤ C₁(X/φ+O(1))+O(log X).

Iteration gives O((log X)²). Bounded multiplicity at a parent bounds all one-hole packets by the same order. Including the neighborhoods of full runs proves the claimed fill bound.

## 3. Suffixes after the last productive full run

Now take sufficiently late bands with the weak guards of origin.md. Parents and witnesses lie in the respective adjacent bands. The productive full-run count per band cannot increase by Section 1, hence is eventually constant. If it vanishes then no high rank and no long full run remains. The bounds (3) now apply on the entire tail with no exceptions, giving U≤√5. This excludes even singleton full runs and the one-hole obstruction finishes the proof.

Suppose instead that the constant is positive. The last productive full run in each band has the last productive full run of the preceding band as parent, by the ordered injection. In each band let Y be the negative upper mark giving the chosen high witness of that last productive run in the **next** band. Write i for its rank, s=i−2 for the resulting negative lower witness, and f for the first fill after the run containing s. As before, reflecting s backwards requires a positive upper mark Z of strength ≥H in the preceding band, strictly after that band's Y and even after its f+1.

Consider lower ranks strictly after s in each band. No such rank has a high positive mark. Otherwise its ancestor would follow Z in the preceding band and require a still later productive run, impossible. Thus any full run starting after s is a singleton, by Section 1. We claim that the limsup bounds u,l on positive and negative lower strengths on these suffixes satisfy

    u ≤ 1+l/φ,       l ≤ (u+1)/φ.                             (4)

In fact a negative lower mark after s reflects backwards to a positive upper mark after Y in the preceding band, by comparison with the high lower witness earlier than s. Such an upper mark has strength at most u+1+o(1). For ranks through f+1 use (2). Afterwards use z_r≤x_r+r+1 except at a full assignment, where (1) applies to the singleton. Conversely a positive lower mark after s reflects backwards to a negative upper mark at rank r after Z, hence r>f+1 in that band. Here z_r≥x_(r−1)+r unless d_(r−2)=r. In the latter case r−2 belongs to a later singleton, and its high start E_(r−2)≥3−o(1) precludes any negative upper mark as in Section 2. Thus the negative upper strength is at most l+φ+o(1). This proves (4).

It follows that u≤√5 and l≤2. Therefore there are no further full runs after the one containing s in sufficiently late bands, even of length one. Let g be the second fill closing the two holes from s. There is no intervening rise to two holes, so the stretch beyond g starts at a reset. For f+1<r≤g, the upper ranks satisfy

    z_r ≤ x_(r−1)+r.

Indeed all gaps from starts through r−1 are ≤r and the remaining old hole fills at g with upper ≤z_i. Thus after Y and through g no positive upper mark reaches even 1.5, using (2) then u−φ≤√5−φ. In particular Z occurs strictly beyond g in its band.

## 4. The remaining one-hole packets

Use the suffix strictly after g in each band. Its gaps permute the suffix. These suffixes need not have matching scaled endpoints. The following sign comparisons ensure that all the relevant witnesses and suppliers stay inside them.

* Every positive lower mark in the suffix reflects back to a negative upper mark **after Z** in the preceding band, hence inside its suffix.
* Every negative lower mark in the suffix of strength ≥n reflects back to a positive upper mark after Y of strength ≥φn>1.58. By the last estimate in Section 3 this too is inside the preceding suffix.

We may now apply the [ordered one-hole counting argument](origin.md) in these suffixes, with the fixed thresholds p and n of Section 2. Each packet has a positive witness at least p and a productive parent because φp>2. The corresponding negative witness has strength at least n. Its positive upper supplier must lie at or before an insertion in a packet. After an insertion the strength is at most √5−φ+o(1). At an ordinary rank E≥φn would imply either x=A+2 with phase ≤2−φn or x=A+3 with phase ≥3−√5−o(1). The margin-four predecessor at gap one less has that exact lower coordinate in either case, forbidding the ordinary choice. This is the same strict phase test as in origin.md with slack.

Thus the productive one-hole counts per suffix are nonincreasing. If equality holds at a positive count, the last productive packet uses the last productive parent of the preceding suffix. Its negative witness requires a still later packet there. Applying the same order argument to that later packet requires one extra productive parent two suffixes back. Hence the counts eventually vanish, leaving no one-hole packets in any sufficiently late suffix.

But each of those suffixes must contain Z, a positive upper mark of strength at least H>3. Its presence in an all-ordinary suffix contradicts u≤√5. This contradiction completes the proof.
