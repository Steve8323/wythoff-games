# The losing heaps sit one below every other Fibonacci number

In the one-heap game where each mover picks the opponent's next subtraction rule, with the lower Wythoff sequence as rule A and its complement as rule B, label A loses only on the empty heap and label B loses exactly on the heaps $F_{2j+1}-1$, $j\ge0$.

## The game and a 25-token puzzle

The subtraction set is

$$S = \{\lfloor j\varphi\rfloor : j \ge 1\}, \qquad \varphi=(1+\sqrt5)/2.$$

Its first terms are 1, 3, 4, 6, 8, 9, 11, 12. The complementary positive integers begin 2, 5, 7, 10, 13.

A position is a heap size together with a label. Label A requires removing an element of $S$. Label B requires removing an element of the complement. The mover removes at most the available number of tokens, then chooses **either** label for the opponent. A player with no legal move loses, even if tokens remain.

Start with 25 tokens under label B. **Take 13, leave 12, and hand the opponent label B.** From 12 under B the only legal removals are 2, 5, 7 and 10, leaving 10, 7, 5 and 2. All four heaps win under either label. Leaving 12 with label A instead would let the opponent take all 12 and win at once.

This is the game of [Horrocks and Trenton, pp. 1–2](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/INTEGERS/papers/ig5/ig5.pdf). We take the Wythoff question at the end of [Nowakowski's A14, p. 66](https://library.slmath.org/books/Book71/files/GONC6-04.pdf#page=12) to refer to the usual lower coordinates of the classical Wythoff losing pairs. The question identifies them by those pairs, and the floor formula above removes any indexing ambiguity.

## The result

**Theorem 1.** Under label A only the empty heap loses. Under label B the losing heaps are precisely

$$n=F_{2j+1}-1,\qquad j\ge0,$$

where $F_0=0$, $F_1=1$ and $F_{r+2}=F_{r+1}+F_r$.

| Odd index | Fibonacci number | Losing heap under B |
|---:|---:|---:|
| 1 | 1 | 0 |
| 3 | 2 | 1 |
| 5 | 5 | 4 |
| 7 | 13 | 12 |
| 9 | 34 | 33 |
| 11 | 89 | 88 |
| 13 | 233 | 232 |
| 15 | 610 | 609 |

## Losing heaps are record minima of a rotation

Membership in $S$ can be read off a rotation of the circle. Put $\alpha=1/\varphi$ and follow the fractional parts $u_i=\{i\alpha\}$. A heap $n$ loses under B exactly when $u_{n+1}$ is smaller than $u_h$ for every index $1\le h\le n$, a record minimum.

From label B a record cannot move to an earlier record, because that move needs the earlier value to be the smaller one. From label B a non-record can always move to one, because records descend in steps of at most $1-\alpha$, which is the width of the window of legal moves. For the golden rotation the records fall at the odd-indexed Fibonacci numbers.

## Proof for a general Beatty rule

Let $1/2<\alpha<1$ be irrational and use

$$S = \{\lfloor j/\alpha\rfloor:j\ge1\}, \quad u_i=\{i\alpha\}, \quad D=1-\alpha,$$

where the braces in $u_i$ denote the fractional part. Call a positive index $i$ a **record** if $u_i$ is smaller than $u_h$ for every positive $h<i$. In particular 1 and 2 are records.

**Theorem 2.** For this rule, A loses only at zero, and B loses exactly at the heaps $i-1$ corresponding to records $i$.

*Proof.* For positive $n$, we have $n\in S$ exactly when $u_{n+1}<\alpha$, because the interval from $n\alpha$ to $(n+1)\alpha$ contains an integer precisely when the floor increases.

Call (0, A) and every $(i-1,\text{B})$ with $i$ a record the proposed losses. We show that every other position reaches a proposed loss and that no proposed loss reaches another. Induction on the heap size then proves the theorem. Both labels at zero are terminal. In the following cases $n>0$.

*Positions that can take everything.* If the label permits removing the whole positive heap, do so. This covers A with $n\in S$ and B with $n\notin S$.

*Label A with $n\notin S$.* Here $n\ge2$ and $u_n=u_{n+1}-\alpha<D<\alpha$, so $n-1\in S$. Take $n-1$ and leave one token under B, a terminal position and the proposed loss for the record 2.

*Label B with $n\in S$.* Let $i\le n$ be a record. Reaching heap $i-1$ means removing $n-i+1$, and the membership test for that number uses $\{u_{n+1}-u_i+\alpha\}$. Since $u_i\le\alpha$, the expression inside the braces is nonnegative and less than two, and its fractional part is at least $\alpha$ exactly when

$$u_i\le u_{n+1}<u_i+D.$$

So the move is legal precisely on this interval.

If $n+1$ is a record, every earlier $u_i$ exceeds $u_{n+1}$ and no such move exists. The heap cannot be emptied either, so this proposed loss reaches no other.

If $n+1$ is not a record, choose the first record $i$ with $u_i<u_{n+1}$. By irrationality and the choice of $i$, the preceding record has height greater than $u_{n+1}$. Record heights drop by at most $D$ each time. Indeed the rotation subtracts $D$ modulo one, so a new minimum must come without wrapping from a previous height at least as large as the old minimum. Hence $u_i+D>u_{n+1}$. Move to $i-1$ and impose B. ∎

## Why the odd Fibonacci indices appear

Take $\alpha=1/\varphi$. For odd $r\ge1$ write $Q=F_r$, $R=F_{r+1}$ and $e=\varphi^{-r}$. The Fibonacci recursion gives

$$Q\alpha-F_{r-1}=e,\qquad R\alpha-F_r=-e/\varphi.$$

By the same recursion, the determinant of the vectors $(Q,F_{r-1})$ and $(R,F_r)$ has absolute value one, so they form an integer basis.

Suppose a positive integer $t$ has $0<t\alpha-s<e$ for some integer $s$. Write $(t,s)$ in this basis with integer coefficients $a,b$. The displayed identities imply

$$0<a-b/\varphi<1.$$

If $b\le0$, then $a\le0$, contrary to $t>0$. Hence $b\ge1$ and $a\ge1$, giving $t\ge Q+R$. Equality gives a new minimum, since its error is $e-e/\varphi=\varphi^{-(r+2)}$.

Starting at $F_1=1$, the next record after each odd-indexed Fibonacci number is therefore exactly the following odd-indexed one. With Theorem 2 this proves Theorem 1.

## Playing it

Testing the odd-indexed Fibonacci numbers up to the heap size takes logarithmically many arithmetic steps. The [winning-move program](source/play.py) compares fractional parts using integer square roots, so large heaps need no floating-point approximation. [Run the proof checks and try a position](source/README.md).

## Related work and scope

The same Fibonacci sequence appears in [Larsson and Fox's subtraction game](https://cs.uwaterloo.ca/journals/JIS/VOL18/Larsson/larsson8.pdf#page=2), where its positive terms specify the legal removals. Here it describes losing heap sizes under B. In [Wythoff partizan subtraction](https://arxiv.org/abs/1510.07155) each player has a permanent set of allowed removals, whereas here the mover chooses the next rule. [Sravankumar](https://arxiv.org/abs/1806.00474) studies that mechanism with initial intervals and finite arithmetic progressions.

This answers the lower Wythoff case of A14 only. In particular, taking the Fibonacci numbers themselves as the permitted removals is a different question.

## Appendix: where each Grundy value occurs

The Grundy value of a position is the least nonnegative integer absent from its options. Both labels at every reachable smaller heap are options. Write $A_n$ and $B_n$ for the two values, so zero marks a loss. Define the **second records** by deleting all record terms from the rotation sequence and taking record minima again, retaining the original indices.

**Theorem 3.** For each fixed $k\ge0$ and every irrational $1/2<\alpha<1$, the value $k$ occurs on A a positive finite number of times. It occurs on B infinitely often with density zero. Apart from a finite beginning, the B occurrences are a union of at most $\lceil\alpha/D\rceil$ sets of the form $q+i-1$, each with its own fixed integer $q$, with $i$ ranging over either records or second records.

Thus $A_n$ tends to infinity. The zeroes of $B_n$ are infinite with density zero, which precludes both eventual periodicity and an eventual constant nonzero increment over a fixed period.

### Eligible intervals

Induct on $k$. If all smaller values occur on A finitely often, eventually $A_n\ge k$. A value above $k$ needs an option of value $k$, so $k$ occurs. For $n\ge1$ every complementary removal $t$ has $t-1\in S$, so every option from B at $n$ is an option from A at $n-1$, and $B_n\le A_{n-1}$. Hence the first heap $p$ with value $k$ has $A_p=k$. Only at $k=0$ can both labels first realize $k$ together. At later heaps the move to $p$ excludes at least one label from having value $k$.

For $n>p$ put $z=u_{n-p+1}$. Call a label eligible if it cannot reach an earlier occurrence of $k$. An eligible label takes value $k$ exactly when all smaller values occur among its options.

Begin with $L=0$, $U=\alpha$. Each later occurrence on A at angle $v$ sets $L=v-\alpha$. Each occurrence on B at angle $v$ sets $U=\min(U,v)$. The eligible angles are $[\alpha+L, D+U)$ for A, and for B

$$[L,\alpha)\ \setminus\!\bigcup_{p<s<n,\ B_s=k}[u_{s-p+1},u_{s-p+1}+D).$$

To check this, first exclude the move to $p$, which requires $z\ge\alpha$ for A eligibility and $z<\alpha$ for B eligibility. An A removal reaches a previous occurrence at a heap $s$ with $p<s<n$ at angle $v$ when $\{z-v+\alpha\}<\alpha$. An earlier A occurrence has $v\ge\alpha$, and avoiding it requires $z\ge v$ on A and $z\ge v-\alpha$ on B. An earlier B occurrence has $v<\alpha$, and avoiding it requires $z<v+D$ on A and excludes exactly $[v,v+D)$ on B.

Throughout, $L<U$. An A update gives $L<U-(2\alpha-1)$. A B update occurs at an angle strictly above $L$, since for the latest A heap $a$ we have $L=u_{a-p}$, and equality would require $n=a-1$. The entire interval $[L,U)$ remains eligible on B.

### Why the intervals shrink

Two facts about irrational rotations are used. First, visits to an open arc have bounded gaps. The pigeonhole principle gives a multiple of $\alpha$ whose distance $\epsilon$ from an integer is positive and smaller than the arc length, and repeated steps of that multiple visit the arc from any starting point within $\lceil1/\epsilon\rceil$ steps. Second, a subsequence of angles converging to a point has index density zero. For every fixed lag bound, the finitely many nonzero rotation distances of those lags are bounded away from zero, so successive indices eventually lie farther apart than the bound.

Partition $[0,\alpha)$ into finitely many bins of width at most $D$. Successive B occurrences of $k$ in one bin have strictly decreasing angles, because each deletes a rightward interval of length $D$. Every infinite such subsequence converges, so the B occurrences have density zero.

Now $U-L$ tends to zero. Otherwise an open interval strictly inside the limiting eligible interval would receive visits with bounded gaps. Excluding all smaller B values removes a set of density zero by induction, and another B occurrence of $k$ inside would force $U$ below its limit. Eventually $U-L\le 2\alpha-1$, and the A interval is empty forever. This closes the induction.

### Why the description is finite

After the last A occurrence, the B components keep their left endpoints unless a deletion splits one. A left endpoint has the form $u_{q-p}$ for the last A heap or a B heap $q$ whose deletion ended there. An exact hit would require $n=q-1$. So each deletion leaves a nonempty left piece and cannot reach across a gap of length at least $D$ into another component. At most $\lceil\alpha/D\rceil$ components fit, so splitting ends. By the bounded-gap argument each component shrinks to its left endpoint and receives infinitely many occurrences.

In the absolute coordinate $\{n\alpha\}$ the left endpoint has phase $\{(q-1)\alpha\}$, and its clockwise distance to a nearby candidate is $u_{n-q+1}$. For all values through $k$, distinct phases eventually occupy disjoint arcs. A phase belongs to at most two values, because it specifies the heap $q$, which has two labels.

For an unshared phase, or the smaller value at a shared phase, nothing smaller interferes once the arcs are disjoint. Each new occurrence reduces the width to the new smallest distance. Once this beats the finite preceding minimum, the indices synchronize with the ordinary records. For the larger value at a shared phase, the smaller value occupies the ordinary records. Delete those indices and repeat the argument. Arbitrarily small distances remain, since ordinary records have density zero and every open interval receives visits with bounded gaps. This proves Theorem 3.

### Two shifts are sometimes necessary

For $\alpha=1/\varphi$ at most two components fit. Let $R$ be the set of losing B heaps from Theorem 1, and let $q+R$ denote a translate of the whole set. After heap 400,

$$B_n=26\quad\Longleftrightarrow\quad n\in(61+R)\cup(65+R),$$

$$B_n=28\quad\Longleftrightarrow\quad n\in(70+R)\cup(74+R).$$

Each line contains two distinct limiting angles, and a single translate would have only one.

These specific shifts rest on a finite calculation as well as on Theorem 3. The outcome proof and the general fixed-value theorem are purely mathematical. The [checker](source/check.py) calculates both Grundy values from the legal moves and uses only heaps 0 through 400 to construct the intervals for values 0 through 30. All their A intervals are empty. The remaining 33 B components have width at most $D$, distinct phases and disjoint arcs, and each current width equals the smallest distance so far for its shift. These conditions ensure the record description persists forever. A further comparison through heap 1,100 checks every predicted occurrence and every proposed winning reply in that range.
