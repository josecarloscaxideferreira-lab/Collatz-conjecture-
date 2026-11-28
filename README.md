# Collatz: reproducibility pack for the computational claims

**What this is.** Scripts and logs behind the note "Collatz cycle equation: proved, verified, open". Each script
reproduces a numerical or exhaustive claim in that note. The logs in `logs/` are real outputs.

**What this is not.** It is not a proof of anything about the conjecture. Collatz is open. The cycle half reduces exactly to
the divisibility `D | F(w)` with `D = 2^K - 3^p > 0`; the divergence half is untouched.

Dependencies: Python 3 with `mpmath` (`pip install mpmath`), and a C compiler (`gcc`) for `pure12.c`. If the output
folder does not allow running binaries, compile into a scratch directory: `gcc -O2 -o /tmp/pure12 pure12.c`.

Notation: a cycle word is `w = (a_1, ..., a_p)` with `K = sum a_i`, `F(w) = sum 3^(p-i) 2^(a_1+...+a_{i-1})`.
`p` is the number of odd steps; "ones" are entries equal to 1.

| File | What it checks | Command | Observed result |
| --- | --- | --- | --- |
| `thresholds.py` | Smallest number of odd steps `p` of a nontrivial cycle if every `n < N` reaches 1 (simplest fraction in an interval, 250-digit arithmetic); continued fraction of `log2 3`; lower bound on the number of ones | `python3 thresholds.py` | `N = 2^40`: `p >= 10,781,274`. `N = 2^68, 2^70, 2^71`: `p >= 72,057,431,991`. `N = 2^72, 2^73`: `p >= 137,528,045,312`. Ones: at least 29,906,536,378 (N = 2^68) and at least 57,079,296,007 (N = 2^72, p = 137,528,045,312) |
| `lr_lemma.py` | The bound `F(w)/2^K < 2(3/2)^r - 1` for words with at most `r` ones, and its sharpness | `python3 lr_lemma.py` | 0 violations in 280,000 random words; the extremal family `(2^m, 1^r)` approaches the bound from below |
| `cycle_identities.py` | Exact identities: minimum-gap bound, one-1 bound `F - D <= 2*3^(p-1)`, hard-chain length formula, residue characterization, corrected concatenation formula, sign lemma, rotation invariance | `python3 cycle_identities.py` | 0 failures in each of A to E (for example 0 of 63,652 for the minimum-gap bound, 0 of 20,000 for the concatenation formula) |
| `pure12.c` | Exhaustive search over all words with entries in `{1,2}` and `D > 1` for `D | F(w)` (trivial cycle excluded) | `gcc -O2 -o /tmp/pure12 pure12.c && /tmp/pure12 31` | 719,232,553 words up to `p = 31` (155 s): no nontrivial candidate. The note previously stated `p <= 26` (24,361,899 words); the extension to 31 is new |
| `extremal_pin.py` | Elementary facts about the largest state of a hypothetical cycle: its predecessor edge, the exceptional configuration `b = 2, c = 1`, and a comparison of two lower bounds on the density of ones | `python3 extremal_pin.py` | Pinning facts hold for all odd `M <= 20000`; admissible classes of `M` mod 144 are 17 and 89 (both 17 mod 72); the counting bound 0.41504 on the density of ones is stronger than the weighted-contraction bound 0.35498 |
| `crt_minimum_state.py` | CRT enumeration of candidate minimum states in the extremal case `p = 72,057,431,991` (reproduces a circulating computation) | `python3 crt_minimum_state.py` | 3,080 pairs, 1,556 with large modulus, 22 candidates with exact run lengths and `m = 7 mod 12`; all 22 leave the 1-or-2 pattern (first deviations at steps 4 to 72) |
| `heuristic_expected_cycles.py` | **Heuristic only.** Expected number of cycle candidates in a random model, for cycles with smallest element at least `M` | `python3 heuristic_expected_cycles.py 200` | For `M = 3` the total over all `p <= 200` is 1.717, of which 1.537 lies in `p <= 26`; the tail beyond `p = 100` is 0.0075 |

## Interpretation

* The thresholds rely on published verification bounds (Barina: all `n < 2^71`) and, for the step from `7.2 x 10^10` to
  `1.375 x 10^11`, on Hercher's result that verification up to `3 x 2^69` suffices (arXiv 2201.00406); that refinement was not
  re-derived here. The simple criterion in `thresholds.py` alone reaches `1.375 x 10^11` only for `N >= 2^72`.
* The extremal case `p = 72,057,431,991` that `crt_minimum_state.py` studies is already excluded by the literature
  (`p >= 137,528,045,312`); the script reproduces the circulating computation and does not bear on actual cycles.
* `heuristic_expected_cycles.py` is a statement about a random model, not a theorem.
* The exhaustive `{1,2}`-word search is a finite computation; it does not cover words with valuations of 3 or more.
