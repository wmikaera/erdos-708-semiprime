# Computational verification

Reproduced on 2 December 2026 (Brisbane time) on a Mac using Python 3.15.2, with assertions enabled. The supplied verifier exited with status 0. These checks refer to the [original research note](https://github.com/wmikaera/erdos-708-semiprime/blob/900991b9b8caf1ffa40712867698d4be056bb7ac/Erdos708_Research_Note.pdf).

## Supplied verifier stdout

Command: `python3 verify_erdos708.py`

```text
Component bounds checked for savings 1 through 15: [1, 3, 4, 6, 8, 11, 13, 15, 18, 22, 26, 30, 35, 40, 45]
Six incidence-pattern checks passed. Upper bounds for n=1..13: [1, 2, 4, 5, 6, 8, 9, 11, 12, 14, 15, 17, 18]
Originals: 100; interval length: 53929
Center: 264821685672201547799316484178336757654287051723446512631281560891127415370009602662606969571
Interval: [264821685672201547799316484178336757654287051723446512631281560891127415370009602662606942607, 264821685672201547799316484178336757654287051723446512631281560891127415370009602662606996535]
Required prime units: 200; center units: 24
Maximum units at any other position: 1
Exact minimum: 177; verified cover size: 177
```

The 100-input set contains 36 lower–lower products (including squares) and 64 lower–higher products. A cover that omits the center needs at least 200 positions. A cover that includes it needs at least $1+(200-24)=177$. The explicit 177-element cover proves equality for this instance.

## Independent computational checks

A separate standard-library implementation used a direct Chinese remainder sum to recover the center. It computed the gcd of each of the 53,929 interval elements with the target product, then counted the usable prime exponents. It obtained the same 200 required units, 24 units supplied by the center, and a maximum of one unit elsewhere. Taking the highest available positions for each residual prime demand produced a separate 177-element cover whose product passed the divisibility check.

For the five exceptions, a dynamic program found the exact minimum for each interval below. Each state tracks the supplied prime exponents capped at the target exponents. Positions with the same capped exponent vector are grouped with their multiplicity.

| $n$ | Interval length | Center | Exact minimum for the instance |
| ---: | ---: | ---: | ---: |
| 3 | 143 | 6006 | 4 |
| 4 | 41347 | 1640282020810413958 | 5 |
| 6 | 42781 | 4730662341272095277761 | 8 |
| 8 | 43259 | 344102842307744537346669862 | 11 |
| 10 | 45649 | 22399620423500424095030155053178 | 14 |

For $n=3$, use $\{77,91,143\}$ and $[5935,6077]$. For $n=4,6,8,10$, take the first $n/2$ primes from $(167,173,179,181,191)$ and all their cross products with $233$ and $239$. Center the interval of the listed length at the listed center, using both endpoints.

The separate implementation also recomputed the component bounds from the three inequalities on page 5. It enumerated incidence sets by their sizes, checked that each incidence graph was a tree, and tested explicit edge deletions against the low-prime degree constraints. It recovered all six pattern counts, `96, 378, 272, 756, 123, 180` in the note's order, and the same upper bounds for $n=1,\ldots,13$.

These checks reproduce the finite calculations and particular interval minima. The universal upper bound relies on the mathematical argument in the original research note. The reproduction provides no peer review or full formal verification.

## Source file hashes

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| [Original `Erdos708_Research_Note.pdf`](https://github.com/wmikaera/erdos-708-semiprime/blob/900991b9b8caf1ffa40712867698d4be056bb7ac/Erdos708_Research_Note.pdf) | 129351 | `315d1710798f0c6eaa93ee732d723681909e8ff4f7d06ec8d0e2c36d85c7043b` |
| `verify_erdos708.py` | 7859 | `1bfb32cdf4f8183b63301e58bd112a54517f453d5c7dcd0e616eef5eee5a9921` |

Check the original PDF and verifier from a local clone:

```sh
git show 900991b9b8caf1ffa40712867698d4be056bb7ac:Erdos708_Research_Note.pdf | shasum -a 256
shasum -a 256 verify_erdos708.py
```
