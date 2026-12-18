# Complementary subtraction

Use Python 3.10 or later with assertions enabled. The code uses the standard library only.

## Try a move

```sh
python3 -BS play.py 25 complement
python3 -BS play.py 12 complement
python3 -BS play.py 12 lower
```

The arguments are a nonnegative integer heap size and the *current* rule. The lower rule permits the positive terms of floor(jφ). The complementary rule permits the other positive integers. A move includes the choice of the next rule. From 25 under the complement, remove 13 and leave 12 under the complement. From there the player to move loses. Choosing lower for the opponent would allow the removal of all 12.

[The command-line tool](play.py) uses the winning move function in [check.py](check.py). It enumerates only odd-index Fibonacci numbers through the requested heap size. It does not build the finite Grundy table during normal play.

## Verify the claims

```sh
python3 -BS check.py
```

Compare with the [expected transcript](expected.txt). The program constructs legal removals directly from the floor definition, calculates the two Grundy values at each heap by the least excluded value rule and checks every outcome and suggested reply through 1,100 tokens. The direct calculation has quadratic time in the chosen heap cutoff.

The finite tail proof takes only the first 401 pairs of values, including the empty heap, to build the admissible angle intervals for each value from 0 through 30. Each interval endpoint is represented by an integer index into the rotation, with exact order comparisons computed by integer square roots. In the output a triple (k,q,1) indicates a complementary occurrence of value k at q plus an odd-index Fibonacci number minus one, restricted to heaps above 400. Every certified component in this range uses the ordinary records. The proof permits second records at larger values or with other irrational slopes.

The comparison at heaps 401 through 1,100 is separate from the finite interval certificate. The conclusions for arbitrary heaps depend on the record and interval arguments in the article.
