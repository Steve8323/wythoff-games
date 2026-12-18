# Fibonacci losses in complementary subtraction

**Abstract.** In a one-heap game where the mover chooses the opponent’s next subtraction rule, we determine all losing positions for the lower Wythoff sequence and its complement. Under the complementary rule they occur exactly one below the odd-indexed Fibonacci numbers. For a general irrational Beatty rule of density above one half, the answer comes from successive minima of a rotation. We also classify the eventual locations of every fixed Grundy value.

## 1. A choice after every move

Start with 25 tokens and a rule forbidding removals from the lower Wythoff sequence. **Take 13 tokens, leave 12, and give the opponent the same rule.** The opponent has several legal moves. Every one loses against best play.

The subtraction set is

$$S = \{\lfloor j\varphi\rfloor : j \ge 1\}, \qquad \varphi=(1+\sqrt5)/2.$$

Its first terms are 1, 3, 4, 6, 8, 9, 11, 12. The complementary set of positive integers begins 2, 5, 7, 10, 13. A position consists of the heap size and a label. Label A requires removing an element of $S$. Label B requires removing an element of its complement. Remove at most the available number of tokens, then choose **either** label for the opponent. A player with no legal move loses, even if tokens remain.

This is the game of [Horrocks and Trenton, pp. 1–2](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/INTEGERS/papers/ig5/ig5.pdf). We take the Wythoff question at the end of [Nowakowski’s A14, p. 66](https://library.slmath.org/books/Book71/files/GONC6-04.pdf#page=12) to refer to the usual lower coordinates of the classical Wythoff losing pairs. The question identifies them by those pairs. We use the explicit floor formula above to remove any indexing ambiguity.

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

For instance, from 12 under B the only legal removals are 2, 5, 7 and 10. They leave 10, 7, 5 and 2. All four heaps win under either label. A player who leaves 12 but chooses A instead gives the opponent an immediate win by taking all 12.

The same Fibonacci sequence already appears in [Larsson and Fox’s subtraction game](https://cs.uwaterloo.ca/journals/JIS/VOL18/Larsson/larsson8.pdf#page=2), where its positive terms specify the *legal removals*. Here the sequence describes *losing heap sizes* under B. In [Wythoff partizan subtraction](https://arxiv.org/abs/1510.07155) each player has a permanent set of allowed removals. In the present game the mover chooses the next rule. [Sravankumar](https://arxiv.org/abs/1806.00474) considers this latter mechanism with initial intervals and finite arithmetic progressions.

## 2. Losing heaps are record minima

We prove a stronger statement. Let $1/2<\alpha<1$ be irrational and use

$$S = \{\lfloor j/\alpha\rfloor:j\ge1\}, \quad u_i=\{i\alpha\}, \quad D=1-\alpha,$$

where braces in $u_i$ denote fractional part. Call a positive index $i$ a **record** if $u_i$ is smaller than every earlier positive-index value. In particular 1 and 2 are records.

**Theorem 2.** For this rule, A loses only at zero, and B loses exactly at the heaps $i-1$ corresponding to records.

For positive $n$, membership in $S$ is equivalent to $u_{n+1}<\alpha$. Indeed the interval from $n\alpha$ to $(n+1)\alpha$ contains an integer precisely when the floor increases.

Whenever the label permits taking the whole positive heap, do so. From A with $n\notin S$ we have $n\ge2$ and $u_n=u_{n+1}-\alpha<D<\alpha$. Thus $n-1\in S$. Take $n-1$ and leave one token under B, a terminal position.

The remaining case is B with $n\in S$. For a previous record $i\le n$, going to the heap $i-1$ requires removing $n-i+1$. This is allowed precisely when

$$u_i\le u_{n+1}<u_i+D.$$

Indeed the membership test uses $\{u_{n+1}-u_i+\alpha\}$. Since $u_i\le\alpha$, the expression inside the braces is nonnegative and less than two. Its fractional part is at least $\alpha$ exactly on the stated interval.

If $n+1$ is a record, no such move exists. Otherwise choose the first record $i$ with $u_i<u_{n+1}$. Its preceding record has height greater than $u_{n+1}$, by irrationality and the choice of $i$. Record heights drop by at most $D$ each time. In fact the rotation subtracts $D$ modulo one, so a new minimum must come from a previous height at least the old minimum, without wrapping. Thus $u_i+D>u_{n+1}$. Move to $i-1$ and impose B. Every proposed winning position reaches a proposed loss, and no proposed loss reaches another. This proves the theorem by induction on the heap size.

## 3. Why odd Fibonacci indices appear

Take $\alpha=1/\varphi$. For odd $r\ge1$, write $Q=F_r$, $R=F_{r+1}$ and $e=\varphi^{-r}$. The Fibonacci recursion gives

$$Q\alpha-F_{r-1}=e,\qquad R\alpha-F_r=-e/\varphi.$$

The determinant of the vectors $(Q,F_{r-1})$ and $(R,F_r)$ has absolute value one, by the same recursion. They form an integer basis. If $t>0$ has $0<t\alpha-s<e$ for some integer $s$, write $(t,s)$ in this basis with coefficients $a,b$. The displayed identities imply

$$0<a-b/\varphi<1.$$

If $b\le0$, then $a\le0$, contrary to $t>0$. Hence $b\ge1$ and $a\ge1$, giving $t\ge Q+R$. Equality gives a new minimum since its error is $e-e/\varphi=\varphi^{-(r+2)}$. Starting at $F_1=1$, the next record after each odd-indexed Fibonacci number is exactly the following odd-indexed one. This proves Theorem 1.

Testing the odd-indexed numbers up to the heap size takes logarithmically many arithmetic steps. The [winning-move program](source/play.py) compares fractional parts using integer square roots, so large heaps need no floating-point approximation.

## 4. The positions of every fixed Grundy value

The Grundy value of a position is the least nonnegative integer absent from its options. Here both labels at every reachable smaller heap are options. Write $A_n$ and $B_n$ for the two values. Zero denotes a losing position.

Define the **second records** by deleting all record terms from the rotation sequence and taking record minima again, retaining the original indices.

**Theorem 3.** For each fixed $k\ge0$ and every irrational $1/2<\alpha<1$, the value $k$ occurs on A a positive finite number of times. It occurs on B infinitely often with density zero. Apart from a finite beginning, the B occurrences are a union of at most $\lceil\alpha/D\rceil$ sets of the form $q+i-1$ for a fixed integer $q$, with $i$ ranging over either records or second records.

Thus $A_n$ tends to infinity. The infinitely many zeroes of $B_n$ have density zero, precluding both eventual periodicity and an eventual constant nonzero increment over a fixed period.

### The intervals left after earlier occurrences

Induct on $k$. If all smaller values occur on A finitely often, eventually $A_n\ge k$. A value above $k$ needs a previous option of value $k$, so $k$ occurs somewhere. For $n\ge1$ every complementary removal $t$ has $t-1\in S$. Thus every option from B at $n$ is also an option from A at $n-1$, implying $B_n\le A_{n-1}$. It follows that the first heap $p$ with value $k$ has $A_p=k$. Only at $k=0$ can both labels first realize $k$ together. At later heaps the move to $p$ excludes at least one label from having value $k$.

For $n>p$ put $z=u_{n-p+1}$. Call a label eligible if it cannot reach an earlier occurrence of $k$. An eligible label takes value $k$ exactly when all smaller values occur among its options.

Begin with $L=0$, $U=\alpha$. Each later occurrence on A at angle $v$ sets $L=v-\alpha$. Each occurrence on B at angle $v$ sets $U=\min(U,v)$. The eligible angles for the two labels are

$$A:\quad [\alpha+L, D+U),$$

$$B:\quad [L,\alpha)\ \setminus\!\bigcup_{p<s<n,\ B_s=k}[u_{s-p+1},u_{s-p+1}+D).$$

To check these formulas, first exclude the move to $p$, which requires $z\ge\alpha$ for A eligibility and $z<\alpha$ for B eligibility. For a subsequent occurrence at angle $v$, an A removal reaches that heap when $\{z-v+\alpha\}<\alpha$. An earlier A occurrence has $v\ge\alpha$. Avoiding it requires $z\ge v$ on A and $z\ge v-\alpha$ on B. For an earlier B occurrence, $v<\alpha$. Avoiding it requires $z<v+D$ on A and excludes exactly $[v,v+D)$ on B. These are the claimed updates.

Throughout the process $L<U$. An A update gives $L<U-(2\alpha-1)$. A B update occurs at an angle strictly above $L$, since for the latest A heap $a$ we have $L=u_{a-p}$, and equality would require $n=a-1$. The entire interval $[L,U)$ remains eligible on B.

### Why the intervals shrink

We use two elementary facts about irrational rotations. Visits to an open arc have bounded gaps. To see this, the pigeonhole principle gives a multiple of $\alpha$ whose distance $\epsilon$ from an integer is positive and smaller than the arc length. Repeated steps of that multiple in the resulting direction visit the arc from any starting point in at most $\lceil1/\epsilon\rceil$ such steps. Conversely, a subsequence of angles converging to a point has index density zero. For every fixed lag bound, the finitely many nonzero rotation distances of those lags are bounded away from zero. Eventually successive indices of the subsequence must be farther apart than the bound.

Partition $[0,\alpha)$ into finitely many bins of width at most $D$. Successive B occurrences of $k$ in one bin have strictly decreasing angles because each deletes a rightward interval of length $D$. Every infinite such subsequence converges, so all B occurrences together have density zero.

Now $U-L$ must tend to zero. Otherwise an open interval strictly inside the limiting eligible interval would receive visits with bounded gaps. Excluding all smaller B values removes a set of density zero by induction. Another B occurrence of $k$ inside the interval would force $U$ below its limit. Thus eventually $U-L\le 2\alpha-1$, making the A interval empty forever. This closes the induction.

### Why the remaining occurrences have a finite description

After the last A occurrence, the remaining B intervals have fixed left endpoints unless a deletion splits a component. A left endpoint has the form $u_{q-p}$ for the last A heap or a B heap $q$ whose deletion ended there. An exact hit would require $n=q-1$. Each deletion therefore leaves a nonempty left piece, and cannot reach across a gap of length at least $D$ into another component. At most $\lceil\alpha/D\rceil$ components fit, so splitting ends. Every component must shrink to its left endpoint by the same bounded-gap argument. Each therefore receives infinitely many occurrences.

In the absolute coordinate $\{n\alpha\}$ the left endpoint has phase $\{(q-1)\alpha\}$. Its clockwise distance to a nearby candidate is $u_{n-q+1}$. For all values through the fixed $k$, distinct phases eventually occupy disjoint arcs. The same phase can belong to at most two values because it uniquely specifies the heap $q$, which has only two labels.

For an unshared phase or the smaller value at a shared phase, no smaller value interferes with the arc once the arcs are disjoint. Each new occurrence reduces the width to the new smallest distance. Once this beats the finite preceding minimum, the indices synchronize with the ordinary records. For the larger value at a shared phase, the smaller value occupies the ordinary records. Delete those indices and repeat the argument. Arbitrarily small distances remain since ordinary records have density zero and every open interval receives visits with bounded gaps. This proves Theorem 3.

## 5. Two shifts are sometimes necessary

For $\alpha=1/\varphi$, at most two components fit. Let $R$ be the set of losing B heaps from Theorem 1. After heap 400 the following equalities hold, with $q+R$ denoting a translate of the entire set.

$$B_n=26\quad\Longleftrightarrow\quad n\in(61+R)\cup(65+R),$$

$$B_n=28\quad\Longleftrightarrow\quad n\in(70+R)\cup(74+R).$$

Each line contains two distinct limiting angles. A single translate would have only one.

The [checker](source/check.py) calculates both Grundy values from the legal moves and uses only heaps 0 through 400 to construct the intervals for values 0 through 30. All their A intervals are empty. The remaining 33 B components have width at most $D$, distinct phases and disjoint arcs. Each current width equals the smallest distance so far for its shift. These conditions ensure the record description persists forever. A further comparison through heap 1,100 checks every predicted occurrence and every proposed winning reply in that range.

[Run the proof checks and try a position](source/README.md). The outcome proof and the general fixed-value theorem are mathematical. The specific shifts through value 30 also use the finite calculation. This answers the lower Wythoff case of A14 only. In particular, taking the Fibonacci numbers themselves as the permitted removals is a different question.
