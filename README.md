# Erdős #271 — Stanley sequence S(0,4) certified to a_200000

## Statement (Erdős Problem #271)

Let $A(n)=\{a_0<a_1<\cdots\}$ be defined by $a_0=0$, $a_1=n$, and
$a_{k+1}$ the least positive integer such that $\{a_0,\dots,a_{k+1}\}$
contains no three-term arithmetic progression. Can the $a_k$ be
explicitly determined? How fast do they grow?
(https://www.erdosproblems.com/271)

Odlyzko–Stanley characterised $A(3^m)$ and $A(2\cdot3^m)$ and
conjectured every $A(n)$ eventually satisfies either
$a_k\asymp k^{\log_2 3}$ (regular) or $a_k\asymp k^2/\log k$
(irregular). No sequence is known to satisfy the second rate;
Lindhurst's data suggest $A(4)=S(0,4)$ (OEIS A005487) does, while
Sothanaphan (arXiv:2512.11983, Dec 2025), from data to $k=20{,}000$,
conjectures instead that the lower bound is $\Omega(k^{2-\delta})$,
$\delta>0$ (troughs of $q_k=a_k\log k/k^2$ decaying roughly like
$k^{-0.1}$ in log–log coordinates), with $O(k^2/\log k)$ only as an
upper bound.

## Outcome class

**Finite partial result (exact computation).** Erdős #271 remains
open; no explicit description or growth law is proved here. No prize
is attached to #271 (Erdős Problem a Day board, 23 Dec 2026: OPEN
PARTIAL, no prize tag) and none is claimed.

## Result

Exact greedy prefix of $S(0,4)$ through index $K=200{,}000$
(zero-based, $a_0=0$, $a_1=4$), ten times the $k\le20{,}000$ range
used by Sothanaphan and certified in the Erdős Problem a Day working
report (July 2026):

- $a_{200000} = 1{,}333{,}042{,}839$, $q_{200000}=0.4067804433$.
- Data: `data/seq200000.bin`, 200,001 uint32 little-endian values.
  SHA-256 (file) `863fc810e1e8a3bd24a6ddd3a1c2f6276b69b16be2c2a00ce6076479f0935ca2`;
  SHA-256 (le64 encoding) `febfa03a883dbfced424523a5495e053c98287dcbcbef0864592598ed091d4ff`.
- The $a_0..a_{20000}$ prefix hash (le64) is
  `845d8b86c929fdeaa48d439f9f8db717cc572de98796d9b3b001d8615f2d7923`,
  identical to the Erdős Problem a Day report — an external anchor.

Checkpoints ($q_j=a_j\log j/j^2$; full table in `logs/analysis.json`):

| $j$ | $a_j$ | $q_j$ |
|---:|---:|---:|
| 10,000 | 5,159,756 | 0.475231 |
| 20,000 | 14,757,568 | 0.365378 |
| 50,000 | 87,844,279 | 0.380182 |
| 100,000 | 259,638,487 | 0.298920 |
| 150,000 | 600,268,858 | 0.317966 |
| 200,000 | 1,333,042,839 | 0.406780 |

Growth statistics over the new range $20{,}001\le j\le200{,}000$:

- $q_j$ ranges over $[0.282083,\,0.503758]$; minimum at
  $j=173{,}729$ ($a_j=705{,}643{,}810$), maximum at $j=24{,}688$.
- Dyadic-block minima of $q_j$ keep decreasing:
  0.411843 ($j<2048$), 0.388827, 0.357647, 0.333616, 0.320817,
  0.297004, 0.288559, 0.282083 ($131072\le j\le200000$), while block
  maxima also drift down (0.542276 at $j=2089$ is the largest $q_j$
  for $j\ge1000$; no new record high after $j=2089$).
- In Sothanaphan's coordinates $y=\log q_j$, the new data stay
  strictly inside his hand-drawn band: $y\le-0.6857$ (his upper line
  $-0.64$ is never crossed) and $y$ never falls below his slanted
  lower line $-0.1\log j-0.14$ (minimum $y=-1.2656$ at $j=173{,}729$).
  This is consistent with, but does not prove, his conjecture that
  $\Theta(k^2/\log k)$ fails on the lower side.
- Largest gap: $a_{177158}-a_{177157}=91{,}543{,}408$ after
  $a_{177157}=951{,}438{,}712$.

Finite data cannot prove or disprove an asymptotic law; the
statistics above are descriptive evidence only.

## Method and verification

- `gen_bit.c` — forward-marking generator: on accepting $y$, mark
  every future endpoint $2y-x$ ($x$ earlier) in a bitset; next term
  is the least unmarked integer. Run: `nice -n 10 ./gen_bit 200000
  2147483647 seq200000.bin`, 919.8 s CPU (shared machine, `nice -n
  10`); log in `logs/gen200k.log`. Pilots: $K=20{,}000$ reproduces
  the report hash and checkpoints ($a_{1999}=259{,}183$,
  $a_{2000}=262{,}751$); byte-array and bitset generators agree
  byte-identically at $K=50{,}000$ ($a_{50000}=87{,}844{,}279$).
- `verify.c` — independent certificate checker. From the shipped
  data alone it rebuilds **all** pair endpoints $2y-x\le a_K$ and
  checks both directions: no term is an endpoint (3-AP-free), and
  every omitted integer in $[5,a_K]$ is an endpoint (greedy
  completeness). Together these certify the file is exactly the
  greedy prefix, regardless of generator correctness. Result in
  `logs/verify200k.log`.
- `oracle.py` — definition-level candidate oracle (reject $c$ iff
  $2y-c$ is already present); agrees with the generator to $K=2000$.
- `negative_controls.py` — six mutations of the $K=2000$ prefix
  (term $\pm1$, deletion, replacement, wrong seed, last term $+2$)
  are all rejected by `verify.c`; the original passes.
- `analyze.py` — recomputes every statistic quoted above from the
  data file (`logs/analysis.json`).
- `./run.sh` — clean-copy test: rebuilds, regenerates $K=20{,}000$,
  checks the external hash, certificate-verifies it, runs oracle and
  negative controls, certificate-verifies the shipped $K=200{,}000$
  data, and diffs the analysis. (The certificate step is the slow
  part, several minutes CPU.)

Adversarial self-audit: `ADVERSARIAL.md` (indexing convention, cap
truncation soundness, verifier completeness, overflow, novelty
limits). No independent human review.

## Novelty caveats

Searches on 24 Dec 2026: erdosproblems.com/271 and its forum thread
(open; comment data to $k=2000$), Erdős Problem a Day report/board
(certified $A(4)$ to $a_{20000}$, OPEN PARTIAL, no prize), OEIS
A005487 (entry displays the initial terms; no table to $10^5$ found),
Zenodo/DataCite searches (no #271 census; Dec-2026/Nov-2026 Delegate
work improves a universal lower-bound constant for Stanley/covering
sequences, Lean-checked drafts, but computes no $S(0,4)$ census and
does not solve #271), Sothanaphan arXiv:2512.11983 (data to
$k=20{,}000$). Lindhurst (1990) computed $S(0,4)$ "for large values"
according to secondary sources; the extent was not located. Claim is
therefore only: first certified public table of $S(0,4)$ to
$a_{200000}$ found in these searches — search-based novelty, not a
priority proof. The problem is not resolved in substance by any
source found.

## AI disclosure

Produced with AI assistance (Muse Spark 1.3, an AI agent): code,
computation, verification and drafting were AI-generated under David
Balsa's direction. David authorized this work but did not personally
check the computation. Not peer reviewed.
