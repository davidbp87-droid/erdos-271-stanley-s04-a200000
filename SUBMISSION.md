# Submission — Erdős #271 — PARTIAL (finite exact computation)

**Claim.** Exact greedy prefix of the Stanley sequence $S(0,4)$
($a_0=0$, $a_1=4$, each next term the least integer creating no
three-term arithmetic progression) through index $K=200{,}000$:
$a_{200000}=1{,}333{,}042{,}839$. This extends by a factor 10 the
$k\le20{,}000$ range used by Sothanaphan (arXiv:2512.11983) and
certified in the Erdős Problem a Day working report; the
$a_0..a_{20000}$ prefix SHA-256 (le64)
`845d8b86c929fdeaa48d439f9f8db717cc572de98796d9b3b001d8615f2d7923`
matches that report exactly. Full data (200,001 uint32 LE values,
SHA-256 `863fc810e1e8a3bd24a6ddd3a1c2f6276b69b16be2c2a00ce6076479f0935ca2`)
are in the repository.

Growth statistics in the new range, for
$q_j=a_j\log j/j^2$: $q_j\in[0.282083,0.503758]$ for
$20{,}001\le j\le200{,}000$, minimum at $j=173{,}729$; dyadic-block
minima of $q_j$ decrease monotonically across blocks
(0.411843, 0.388827, 0.357647, 0.333616, 0.320817, 0.297004,
0.288559, 0.282083) and no $q_j$ for $j\ge1000$ exceeds the early
record $0.542276$ at $j=2089$. In Sothanaphan's coordinates
$y=\log q_j$ the new data stay strictly inside his band
($y\le-0.6857$, never below $-0.1\log j-0.14$), consistent with his
conjecture that $\Theta(k^2/\log k)$ fails on the lower side.
Largest gap $91{,}543{,}408$ after $a_{177157}=951{,}438{,}712$.
Finite data only; no asymptotic law is proved or disproved.

**Outcome class.** Finite partial result only. Erdős #271 (explicit
description and growth of $A(n)$) remains open; no prize is attached
to #271 and none is claimed.

**How to check.** Repo: https://github.com/davidbp87-droid/erdos-271-stanley-s04-a200000

- `./run.sh` — clean-copy test: rebuilds both C programs, regenerates
  $K=20{,}000$ and checks the external prefix hash, certificate-
  verifies it, runs the definition-level oracle (agrees to $K=2000$)
  and six negative controls (all rejected), certificate-verifies the
  shipped $K=200{,}000$ data, diffs the analysis.
- Certificate (`verify.c`): from the data file alone, rebuilds all
  pair endpoints $2y-x\le a_K$ and checks both directions — no term
  is an endpoint (3-AP-free) and every omitted integer in $[5,a_K]$
  is an endpoint (greedy completeness). This certifies the table
  independently of the generator.
- Full regeneration: `gcc -O3 -march=native -o gen_bit gen_bit.c &&
  nice -n 10 ./gen_bit 200000 2147483647 seq200000.bin` (~920 s CPU
  on a shared machine).

**Novelty caveat.** Dated searches on 24 Dec 2026 (erdosproblems.com/271,
Erdős Problem a Day report/board, OEIS A005487, Zenodo/DataCite,
Dec-2026 claims) found no certified $S(0,4)$ table beyond
$a_{20000}$ and no resolution of #271; Nov-2026 Delegate work
improves a universal lower-bound constant but computes no census.
Lindhurst (1990) computed $S(0,4)$ for large values per secondary
sources, extent not located. Search-based novelty only, not a
priority proof.

**Consent and AI disclosure.** I consent to publication of this
submission and the linked repository. Produced with AI assistance
(Muse Spark 1.3): code, computation, verification and drafting were
AI-generated under my direction. I authorized this work but did not
personally check the computation. Not peer reviewed. Adversarial
self-audit only; no independent human review is claimed.

— David Balsa <davidbp87@gmail.com>
