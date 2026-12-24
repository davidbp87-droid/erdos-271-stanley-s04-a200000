# Adversarial self-audit (depth 2/2, no independent reviewer)

- Indexing: a_0=0, a_1=4 (erdosproblems.com/271 notation). The forum
  comment "a_2000=259183" counts list entries; in zero-based notation
  a_1999=259183, a_2000=262751. Sothanaphan's plots use the shifted
  labelling too (noted in the Erdős Problem a Day report). All numbers
  here are zero-based; the prefix SHA-256 (le64, a_0..a_20000) matches
  that report exactly, pinning the convention.
- Cap truncation: the generator marks endpoints only up to cap=2^31-1.
  This is sound iff a_K <= cap, since every candidate c <= a_K that is
  covered is covered by an endpoint equal to c itself, which is <= cap
  and therefore marked. The run asserts a_K < cap (see log). The
  certificate verifier does not use the cap at all: it rebuilds all
  pair endpoints <= a_K from the shipped data and checks both
  directions, so even a generator bug cannot pass silently.
- Verifier completeness: (ii) no term is a pair endpoint 2y-x (x<y)
  is exactly 3-AP-freeness for progressions whose largest term is in
  the set (any 3-AP x<y<z in the set gives z=2y-x). (iii) every omitted
  c in [5,a_K] is a pair endpoint is exactly greedy minimality at the
  moment c was passed (the covering pair lies below c, hence was
  already present). Integers 1,2,3 are excluded by the seed {0,4},
  matching the definition (candidates exceed a_1=4).
- Overflow: a_K < 2^31, endpoints 2y-x computed in uint64. Sequence
  file is uint32 little-endian, K+1=200001 entries.
- Negative controls: six mutations of the K=2000 prefix (term +-1,
  deletion, replacement, wrong seed, last term +2) are all rejected
  by verify.c; the unmutated prefix passes.
- Novelty is search-based only (24 Dec 2026): erdosproblems.com/271,
  Erdős Problem a Day report/board, OEIS A005487, Zenodo/DataCite
  searches, Sothanaphan arXiv:2512.11983 (data to k=20000), Delegate
  Nov-2026 bound work (no census). Lindhurst (1990) computed S(0,4)
  "for large values" per secondary sources; the extent was not located,
  so no priority claim is made beyond "first certified public table to
  a_200000 found in these searches".
- Finite data cannot prove or disprove Theta(k^2/log k); q_j statistics
  are descriptive evidence only.
