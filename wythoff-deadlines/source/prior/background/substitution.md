# Residue counts from approximate Fibonacci substitution

This lemma applies to the full slice before deleting any initial pairs. Assume the nonnegative integers are partitioned into pairs (a,b), a≤b, with distinct gaps d=b−a. A diagonal pair counts as a singleton and there is at most one. No assumption on monotone gaps or on a game is needed until the application.

Let W(x)=1 for a lower endpoint, including a singleton, and 0 otherwise. Let A(x) count lower endpoints less than x. Let D(x) be one plus the largest gap starting below x, or zero for an empty list, and H(x)=D(x)−A(x). At a lower endpoint x, call d<D(x) a **fill**, d>D(x) a **jump** of size d−D(x), and d=D(x) ordinary. Write Q(T) for the number of fills starting below T. The sum of jump sizes there is exactly H(T)+Q(T).

**Lemma.** Fix any integer L≥1 and ε>0. For any integer interval I⊆[0,T) and any residue r modulo L,

    | #{x in I with W(x)=1 and x≡r} − |I|/(φL) |
          ≤ ε|I|/L + C(L,ε) (1+H(T)+Q(T)).

In particular sublinear total disorder gives uniform residue counts up to o(T) error. A version local to I and finitely many smaller intervals is proved below. For I and I+d inside [0,T), inclusion-exclusion gives

    #{x in I with x≡r and W(x)=W(x+d)=1}
       ≥ (2/φ−1−2ε)|I|/L − 1 − 2C(L,ε)(1+H(T)+Q(T)).

The leading coefficient is positive for ε=1/16.

## Proof

Put F(x)=x+D(x). It is strictly increasing, F(0)=0, and blocks [F(x),F(x+1)) partition the nonnegative integers. Use the substitution σ(1)=01 and σ(0)=1.

For a fresh gap (ordinary or jump), its upper endpoint equals F(x+1)−2 inside its own block. Thus, except at a jump, a fill, a singleton, or a block containing the upper endpoint of a fill, the word on this block is exactly σ(W(x)). Indeed an ordinary block has its own upper endpoint then one lower endpoint. A block for W(x)=0 has length one and can contain no fresh upper endpoint. These facts include the possible interactions between distant pairs.

For any interval J write JUMP(J) for the sum of jump sizes, q(J) for the count of fills starting there, and u(J) for the count of upper endpoints of fills there. The number of defective blocks with x in J is at most

    b(J)=1+JUMP(J)+q(J)+u([F(min J),F(1+max J))).

The constant one covers the possible singleton. Always F(x+1)−F(x)≤2 plus the jump size at x.

### Exact blocks have uniform residue densities

Let α=1/φ. The word on positive integers whose ones occur at floor(φn), n≥1, contains both σ^p(0) and σ^p(1) as intervals for every p. To see this, take the classical pairs (floor(φn),floor(φ²n)) including n=0. These partition the nonnegative integers by the complementary Beatty property. Directly, for positive k the indicators for k in the two sequences are the differences of consecutive floors at k,k+1 with multipliers α and 1−α, and their sum is one. All pairs are ordinary. Apart from the singleton block x=0, the exact substitution therefore applies. Iterating from any positive index carrying the specified letter gives the desired interval.

On the positive integers the word is floor((x+1)α)−floor(xα), the test that {xα} lies in [1−α,1). Along x≡r mod L these fractional parts progress by the irrational step Lα. The frequency in a long interval tends uniformly in the initial phase to α. For an elementary justification take a convergent a/q to Lα with error <1/q². In a block of q terms every point differs on the circle from the corresponding translated q-grid point by <1/q. The count in any fixed arc differs from q times its length by at most six. Split a longer progression into q-blocks and a remainder, first choosing large q and then large total length. This proves uniformity including arbitrary translates of word intervals and all residues.

Since both substitution lengths grow without bound, choose p=p(L,ε) so either word σ^p(0) or σ^p(1) of length n, placed anywhere, has its count in every residue within εn/L of αn/L.

### Controlling the errors under iteration

For nonempty I let I_j be the interval of all x whose j-fold block [F^j(x),F^j(x+1)) meets I, with I_0=I. The p-fold blocks partition I after clipping at its ends. Mark the at most two partially clipped blocks, and every block with a defective substitution anywhere in its expansion. Among fully contained blocks each defect charges just one ancestor. Thus at most

    M=2+sum_{j=1}^p b(I_j)

blocks are marked. Every other block is an exact σ^p word. The marked portion of I has length at most

    2^p M + sum_{j=1}^p 2^(j−1) JUMP(I_j),

where JUMP(I_j) means the jump-size sum on that interval. Indeed, at each expansion a set of m parent indices has at most 2m children plus the jump sizes there. Discard children whose blocks miss I at every step. The displayed length bounds the absolute residue discrepancy on the marked portion, giving the local version.

For the stated global bound, all I_j lie in [0,T) because F(x)≥x. The final block indexed in each I_j can overhang T and contain many late upper endpoints, but counts as only one defective block. Thus each b(I_j) in the estimate for M can be replaced by 2+H(T)+3Q(T). Each jump-size sum is at most H(T)+Q(T). This proves the lemma.

## Application to a delayed gap

In a Wythoff slice at value zero, suppose d is already below D(x) and still unused throughout I. Assume that for x≡r mod L in I, no prefix-changing move excludes the pair (x,x+d). If W(x)=W(x+d)=1 then x is a fresh coordinate and x+d is not an earlier upper endpoint. The greedy rule must assign a gap less than d at x, since d was available but remains unused. This is a fill. Hence the simultaneous count above is at most q(I). In the global form, |I|=O_L(1+H(T)+Q(T)) whenever I and I+d lie below T. In the local form use only q(I) and the displayed error totals for the two intervals.

Thus if H(T)+Q(T)=o(T), a residue that remains available cannot leave a gap unused across intervals of length comparable to T. This conclusion alone does not show that the game's total disorder is sublinear. A single old fill still counts as one event regardless of the distance between its two endpoints.

## A bounded-error theorem when only sparse gaps escape permanent blocking

Here is a conditional application that does **not** assume sublinear total disorder. Use the normal-play, zero-Grundy slice and the greedy construction. The following hypotheses refer to blockers from strictly smaller prefixes at the candidate (x,x+d).

1. For some constant C, if d>x/φ+C there is no such blocker.
2. For x≥φd+C the blocker test is periodic in x with fixed period L, which may depend on this slice. Let E consist of the gaps d admitting at least one unblocked residue there.
3. Each dyadic interval [2^j,2^(j+1)) contains at most a fixed number of elements of E.

Then H is bounded, and the pairs listed by lower endpoint satisfy

    a_n=φn+O(1),   d_n≤n+O(1),   sum_{n<m}|d_n−n|=O(m).

The stronger two-sided d_n=n+O(1) and b_n=φ²n+O(1) hold away from at most O(log(m+2)) exceptions among the first m ranks. This does not prove exact eventual increments or a pointwise constant lower error for the exceptional gaps.

### Deficit estimates

Write P(t)=t/φ−A(t) and N(t)=−P(t). At a jump starting at x the chosen gap is ≤x/φ+O(1). Indeed every candidate gap at or above D(x) has an unused upper endpoint and gap, and the first one above x/φ+C is free of prefix blockers. Thus H can increase only to at most P(x)+O(1). At every cut, the number of holes outside E that can be filled later is O(1). To see this take the last jump x before that cut. Every hole at the cut was already present immediately after that jump. A gap outside E still fillable then must satisfy x<φd+C, whereas d≤x/φ+O(1). Without any jump there are no holes.

For r=floor(t/φ), count upper endpoints below t from lower endpoints below r. At most max(0,D(r)−(t−r)) of these can lie at or above t since the gaps are distinct. With A(t)+B(t)=t+δ(t), where B counts upper endpoints and 0≤δ(t)≤1, this gives

    N(t) ≤ max(P(r),H(r))+O(1).                             (1)

Put w=w(t) equal to the first integer satisfying w+A(w)≥t. Then t/2≤w≤2t/3+1 since w/2≤A(w)≤w, and A(w)≤t−w+1. A pair beginning at or after w but ending below t needs a gap less than t−w≤A(w)≤D(w), so fills a hole present at w. If q_E(I) counts fills of gaps in E that start in I, this gives

    B(t) ≤ A(w)+O(1)+q_E([w,t)),
    P(t) ≤ N(w)/φ + O(1) + q_E([w,t)).                     (2)

For the last inequality use w≥(t−N(w))/φ. These constants are uniform.

### A large deficit would require many long-lived holes

Suppose P is unbounded. Take arbitrarily large record values M=P(T). At all times through T, H≤M+O(1) and N≤M+O(1) by (1). By (2), at w=w(T) at least (1−1/φ)M−O(1) distinct holes in E must be filled later by pairs ending below T. For clarity this counts holes already at w, using the first inequality in (2) with that smaller count. Call this collection R. Every d in R is <T.

There is a constant c>0 such that, for large M, at least cM of these gaps are simultaneously holes throughout a run of at least cM full dyadic intervals below w. Indeed, let 2^k≤w<2^(k+1). If at most B≥1 exceptional gaps occur per band, take m=floor((1−1/φ)M/(4B)). At most B(m+4) members of R have d≥2^(k−m−2), since T≤2w. The remaining gaps satisfy d<2^(k−m)/4. They are already below D(t)≥A(t)≥t/2 at the start of [2^(k−m),2^k), and stay unused throughout. They also have φd+C below its start for large M. Indeed |R|≤B(k+2)+1 implies k−m grows at least linearly in M. Thus the whole run begins at a scale much larger than M.

On this run there are only O(M) exceptional fills in total. Each uses either a gap below D at the start, of which at most H at the start are unused, or an element of E between that initial D and the final D. These D values lie between half the starting scale and twice the ending scale, using H≤M+O(1). The latter contribution is O(m+1). Consequently, given any fixed integer b, some b consecutive dyadic bands in the run form a window [R₀,2^b R₀) with only O_b(1) exceptional fills. This follows by splitting the run into disjoint b-band windows and averaging.

### A quiet window has a long stretch without jumps

For s≤t in this window,

    cM ≤ H(s) ≤ H(t)+O_b(1).

The second inequality counts old holes at s filled through t. Only O(1) outside E are ever fillable and only O_b(1) inside E are filled in the window. For t≥4R₀ in the window, apply (2) and then (1) at w(t). For large R₀, the argument r=floor(w(t)/φ) lies between t/4 and t. Thus

    P(t) ≤ max(P(r),H(r))/φ + O_b(1).

Fix an integer h with φ^(−h)<c/4. For every t≥4^h R₀ in the window, h iterations give

    P(t) ≤ max(M/φ^h, H(t)/φ) + O_b(1).

Hence D(t)−t/φ=H(t)−P(t) grows at least proportionally to M there. No jump can occur there, since at a jump we would have D(t)<d≤t/φ+O(1). The total number of fills on this final stretch is at most M+O(1), because H decreases by one at every fill and never increases.

### An old hole must be available

Take p from the local substitution lemma for L and ε=1/16. Take b large enough, depending only on h,p, so this final stretch contains [Y,100·3^(p+2) Y) where Y=4^h R₀. Choose S=10·3^(p+1)Y and I=[S,2S). For any of the retained old holes d, both I and I+d lie in [S,3S). In all the required ancestor intervals the starts lie in the final stretch. Indeed F(x)≥x, and F(x)≤2x+M+O(1)≤3x there. By monotonicity even F^(p+1)(Y)<S. Thus each ancestor up to depth p has lower endpoint at least F(Y), and its upper endpoint below 3S. A fill whose upper endpoint contaminates one of those substitution blocks must itself have started after Y, because its upper endpoint is strictly below F at its start. All defect sums in the local lemma are therefore O_{p,b}(1+M).

The old hole d has an available residue on I by hypothesis 2. The simultaneous lower-endpoint count on this residue is at least (2/φ−1−2ε)S/L−O_{p,b}(1+M). This exceeds the entire number of fills since S/M tends to infinity. The delayed-gap argument gives a contradiction. Thus P is bounded above. The jump bound now bounds H, and (1) bounds N. Consequently A(t)=t/φ+O(1) and D(t)=t/φ+O(1).

At x=a_n, A(x)=n gives a_n=φn+O(1), and d_n<D(x+1) gives d_n≤n+O(1). The distinct gaps are nonnegative, so their first m values have sum at least m(m−1)/2. The total negative deviations from rank cannot exceed the total positive deviations, proving the absolute-error estimate. For d outside E the inability to use that gap beyond x=φd+C gives d_n≥n−O(1). Only O(log(m+2)) elements of E can be below m+O(1). This proves the stated strengths and leaves open whether a rare admissible gap can be used arbitrarily late.

## How to test the sparse hypothesis from exact smaller slices

For a single positive fixed heap k, suppose all smaller slices j have exact tails of the certified form. For large d their first coordinates at gap d are

    a_j(d)=floor(φd)+c_j+ε_j(d),

with ε_j in {−1,0,1}. Suppose they have the bracket recurrence in the exact certificate. Errors occur only O(1) times per dyadic band. Indeed put t₀=floor(d/φ), t=a_j(d)−d−c_j. Then t=t₀+ε_j(d), and a_j(t)−c_j<d≤a_j(t+1)−c_j. If t=t₀−1, this forces ε_j(t₀)=1 and d=floor(φt₀)+1. If t=t₀+1, it forces ε_j(t₀+1)=−1 and d=floor(φ(t₀+1)). Each error at index v therefore has at most one successor near φv. The errors form finitely many increasing chains starting from the finite initial part, giving the dyadic bound.

Hypotheses 1 and 2 follow from the fixed error bounds on smaller slices and the signed-gap XOR test. Choose L=2^bit_length(k). For u=k−j, each v=i−(i XOR u) depends only on i modulo L and has |v|≤u. The target gap is d+v. For sufficiently large d and x≥φd+C the first coordinate of every such possible target is ≤x. Increasing C handles all present targets at the finitely many smaller gaps and avoids single-heap hits there and on the tail.

For each phase f={φd} in [0,1) and residue r=x−floor(φd) modulo L test whether at least one u in [1,k] and one v obtainable at u satisfy

    i = r−c_(k−u)−floor(φv+f),
    (i bitwise-AND u) = (u+v)/2.

Only the low bits of i matter. This is precisely the signed-gap XOR test away from the shifted error sets. It is finite because the floors are constant on half-open intervals between consecutive breakpoints {−φv}, including 0 and ending at 1. If the test succeeds for all phases and residues, hypothesis 3 holds. Only finitely many shifts of the exceptional chains can escape. This is a sufficient test. It is not asserted to hold for every k.

Independently of that test, at any sufficiently large d at most one residue x modulo L can escape all blockers. For u=2^j≤k use the target d+u alone. The test for blocking asks whether bit j of x−a_(k−u)(d+u) equals one. Once the lower j bits of x are given, avoiding this fixes its next bit. Starting at j=0 gives the assertion.

## A stronger breakpoint test gives full bounded error

In the preceding exact-tail setting, replace the phase test by this finite condition. At every breakpoint f={−φw} for −k≤w≤k and every residue r, require a blocker **using v≠w**. Then E is finite. In particular both d_n=n+O(1) and b_n=φ²n+O(1) hold everywhere. In this case the counting proof is much shorter. At any cut at most O(1) old holes can ever fill, since the ones in E are bounded in number and the last-jump argument applies to the rest. Equations (1) and (2) now give bounded running maxima by the factor 1/φ, with the last term of (2) replaced by the bounded count of old holes. A finite number of gaps outside the lower estimate can be absorbed into its constant.

To prove the test, write s={φv} for an error at index v. A positive error can produce only a negative error at n=floor(φv)+1, where {φn}=(1−s)/φ. A negative error can produce only a positive error at n=floor(φv), where {φn}=1−s/φ. Both identities follow from φ²=φ+1. Thus the distance to 1 for positive errors and to 0 for negative errors contracts by 1/φ. Since there are only finitely many chains, at every sufficiently large erroneous index i the distance from φi to an integer is arbitrarily small.

Distinct w give distinct breakpoints on the unit circle. Take disjoint small neighborhoods. Outside these neighborhoods no shifted index can have an error for sufficiently large d. The ordinary phase test works there by constancy on each half-open interval. Inside one neighborhood only the shift w can carry an error. For every other v, floor(φv+f) is unchanged from its value at the center. At the wrap near 1, all v≠0 change by the same one, absorbed into r. The stronger test therefore covers all cases.

The following tiny exact check uses the certified predecessor offsets c₀ through c₁₆ in the companion slice calculations. It passes for k=3,4 and 6 through 17. Failure for a smaller k is inconclusive.

```python
from math import isqrt

def a(t):
    z = isqrt(5*t*t)
    return (t+(z if t>=0 else -1-z))//2

def covered(k,c):
    for w in range(-k,k+1):
        for r in range(1 << k.bit_length()):
            if not any(((r-c[k-u]-a(v-w)+a(-w)) & u) == (u+v)//2
                       for u in range(1,k+1)
                       for v in range(-u,u+1,2)
                       if v!=w and ((u+v)//2 | u)==u):
                return False
    return True

c = [0,-4,-10,-16,-20,-26,-32,-39,-46,-52,-56,-61,-67,-73,-78,-84,-89]
assert [k for k in range(1,18) if covered(k,c)] == [3,4,*range(6,18)]
```

Here a(t)=floor(φt) for signed integers, and floor(φv+{−φw})=a(v−w)−a(−w). The submask test enumerates exactly the v=2s−u with s a submask of u. Extending this implication to arbitrary k still requires satisfying the breakpoint condition or providing another argument. Bounded error alone does not prove ordered tails.

## When attacks persist from their first occurrence

A different finite condition is sufficient for **exact** eventual increments. Suppose hypotheses 1 and 2 hold. For all sufficiently large d, assume the set of x where (x,x+d) is attacked by smaller prefixes is either empty or an interval of integers unbounded above. When d is first skipped, a gap greater than d is chosen for the first time. At that moment x+d exceeds all prior upper endpoints, d is unused and x is fresh. Therefore a smaller prefix attacks (x,x+d). Under the interval assumption that hole can never be filled later. There are only finitely many fills, since each of the remaining small gaps can be used only once. The counting argument (1)–(2) with a bounded count of fillable old holes gives bounded H. Since H increases by at least one at jumps and decreases by one at fills, there are only finitely many jumps too. This is the reindexed gap conclusion under the stated persistence hypothesis.

A weaker version still gives pointwise bounded errors. Assume the interval condition holds outside a set with O(1) exceptions per dyadic band. Every fill must use an exceptional gap. The previous sparse proof applies verbatim with E restricted to exceptional gaps, since all holes that can be filled later lie there. In particular H is bounded. On any band [X,2X), the number of fills is now O(1). At most H(X) use old holes, and the rest use exceptional gaps in [D(X),D(2X)), spanning only a bounded number of bands. The jump-size sum there is also bounded by the change of H plus the fills. Since x≤F(x)≤2x+O(1), the same holds for counts of upper endpoints of fills on such a band. Thus the local substitution estimates have O(1) error on intervals in [X,2X) and any translate within [X,4X). This follows because the finitely many ancestor intervals and their one-step images are contained in [X/3^(p+1),12X) for large X.

For an actual fill d at x, the first time u with D(u)>d satisfies u=φd+O(1). If x−φd were arbitrarily large, consider the interval [x−s,x) for an arbitrarily large fixed s, taking x so large that u≤x−s and x−s≥φd+C. Both this interval and its translate by d are within [x/2,2x) since d<D(x). The residue of x is unblocked on the interval by periodicity. The local lemma forces a positive proportion of s simultaneous lower endpoints on that residue, apart from O(1) errors independent of s. Their number exceeds the bounded number of fills, contradicting the delayed-gap argument. Thus x≤φd+O(1) at fills too, giving d_n=n+O(1) and b_n=φ²n+O(1) at every rank. This does not by itself preclude infinitely many isolated jumps.

For exact ordered predecessor tails, testing persistence outside a sparse set requires only the ideal floor phases between breakpoints, plus the isolated prefix-only attacks. For an all-large-d test one can include both neighboring integer choices at the single possibly erroneous shift w near a breakpoint, independently for each predecessor. For each resulting finite pattern normalize x by subtracting floor(φd). Each target first coordinate has a fixed normalized offset. Its XOR attack is a fixed residue test from that offset onward, and any permitted singleton attack is at the offset itself. Check the interval property from the smallest offset through one full period beyond the largest. This is a sufficient test. No claim is made that all prefixes pass it.
