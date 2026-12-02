# Erdős Problem #708: the exact semiprime case

Private research by Mikaera Workman. The [published semiprime audit](Erdos708_Research_Note.pdf) derives the semiprime formula for $n\ge 14$ and includes the worked case $g_2(100)=177$. The [Zenodo record](https://doi.org/10.5281/zenodo.24740432) provides the citation. The [original research note](https://github.com/wmikaera/erdos-708-semiprime/blob/900991b9b8caf1ffa40712867698d4be056bb7ac/Erdos708_Research_Note.pdf) contains the proposal for all $n$. [Results](RESULTS.md) records the computational checks, and [References](REFERENCES.md) records the published background and public proof claims.

## The interval product problem

Let $A$ be a set of $n$ distinct integers at least 2. Set $M=\max A$, and let $I$ be any interval of $M$ consecutive positive integers. Define $\tau(A,I)$ as the smallest number of distinct elements of $I$ whose product is divisible by the product of the elements of $A$.

The unrestricted problem asks whether the worst-case minimum $g(n)$ satisfies $g(n)\le (2+o(1))n$, or even $g(n)\le 2n$ for every $n$. Both questions allow arbitrary inputs $A$. Here $g_2(n)$ restricts the inputs to semiprimes, which have exactly two prime factors counted with multiplicity. Prime squares are included. The interval elements can be arbitrary positive integers.

## Original note’s proposed theorem

For every $n\ge 1$, the original research note proposes the exact worst-case minimum

$$
g_2(n)=2n-\left\lceil\sqrt{6n}-\frac32\right\rceil+e(n),
\qquad
e(n)=\begin{cases}
1 & n\in\{3,4,6,8,10\},\\
0 & \text{otherwise}.
\end{cases}
$$

| $n$ | Formula before adding $e(n)$ | Proposed $g_2(n)$ |
| ---: | ---: | ---: |
| 3 | 3 | 4 |
| 4 | 4 | 5 |
| 6 | 7 | 8 |
| 8 | 10 | 11 |
| 10 | 13 | 14 |

The proposed formula sharpens the semiprime asymptotic to $2n-\sqrt{6n}+O(1)$. The lower bound also applies to unrestricted $g(n)$, since semiprime inputs are allowed there. The matching upper bound uses a graph on prime factors and applies to semiprime inputs. The unrestricted asymptotic conjecture and the all-$n$ inequality are separate questions.

The lower construction uses the Chinese remainder theorem to concentrate prime factors at the center of an interval. The upper argument counts the prime factors supplied by shared interval positions. It is analytic for $n\ge 43$ and uses finite integer checks for smaller sizes. For $n=100$, the proposed formula gives 177. An explicit instance with 53,929 interval positions attains that value.

## Reproduce the computations

From the repository root, run the supplied standard-library-only verifier with Python 3.10 or later:

```sh
python3 verify_erdos708.py
```

Run with assertions enabled. The verifier checks finite component bounds and six incidence-pattern exclusions. It also constructs the 100-input interval and a 177-element cover, then checks product divisibility. [Results](RESULTS.md) includes its full output, independent computational checks, and SHA-256 hashes of the source files.

This is a research draft. Originality and priority remain unconfirmed, and peer review and formal verification of the full theorem remain outstanding.
