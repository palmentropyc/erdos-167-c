# Erdős 167 (Tuza's conjecture): joins with triangle-free graphs, substitution into triangle-free graphs

ν(G) is the largest number of edge-disjoint triangles of G, τ(G) the least number of edges meeting all its triangles. Tuza's conjecture says τ ≤ 2ν. Partial results, proved by hand in `PROOF.md`:

A. τ(F ∨ Y) ≤ 2ν(F ∨ Y) for every triangle-free F and every graph Y with at most |F| vertices. With the closure theorem of our earlier note, τ ≤ 2ν for every graph built from triangle-free graphs by disjoint unions and joins.
B. τ ≤ 2ν for every graph obtained from a triangle-free graph H by substituting a graph for each vertex, if each substituted graph has at most as many vertices as its neighbourhood (or is itself "good", for example triangle-free).
C. If H satisfies the conjecture and all its degrees are odd, then so does every graph obtained by substituting arbitrary graphs with equally many vertices for the vertices of H.
D. e(F) + e(Y) ≤ 2ν(F ∨ Y), and so τ(F ∨ Y) ≤ 2ν(F ∨ Y), for arbitrary graphs F and Y with y = |Y| ≤ |F| if the maximum degree Δ of F satisfies Δ + 1 ≤ 2y − (4 − 2√2)y²/|F|.

The theorems hold for all numbers of vertices. For large n and ν(G) ≥ γn² with a fixed γ > 0 the inequality τ ≤ 2ν was already known; see `PROOF.md`, section 6.

The conjecture itself stays open.

Files: `PROOF.md` (statements, proof, sources, limits), `body.md` (short text), `src/check.py` and `src/small.py` (brute-force tests on small graphs; not part of the proof), `run_all.sh` (runs them, Python 3 with the standard library only, about 1 minute), `logs/`, `NOTES.md` (searches and doubts).

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it. It is not formalized.
