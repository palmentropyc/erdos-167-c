# Erdős 167 (Tuza's conjecture): joins with triangle-free graphs, substitution into triangle-free graphs

ν(G) is the largest number of edge-disjoint triangles of G, τ(G) the least number of edges meeting all its triangles. Tuza's conjecture says τ ≤ 2ν. Partial results, proved by hand in `PROOF.md`:

A. τ(F ∨ Y) ≤ 2ν(F ∨ Y) for every triangle-free F and every graph Y with at most |F| vertices. With the closure theorem of our earlier note, τ ≤ 2ν for every graph built from triangle-free graphs by disjoint unions and joins.
B. τ ≤ 2ν for every graph obtained from a triangle-free graph H by substituting a graph for each vertex, if each substituted graph has at most as many vertices as its neighbourhood (or is itself "good", for example triangle-free).
C. If H satisfies the conjecture and all its degrees are odd, then so does every graph obtained by substituting arbitrary graphs with equally many vertices for the vertices of H.
D. e(F) + e(Y) ≤ 2ν(F ∨ Y), and so τ(F ∨ Y) ≤ 2ν(F ∨ Y), for arbitrary graphs F and Y with y = |Y| ≤ |F| if the maximum degree Δ of F satisfies Δ + 1 ≤ 2y − (4 − 2√2)y²/|F|.

The theorems hold for all numbers n of vertices. For parts of these classes τ ≤ 2ν was already known (details in `PROOF.md`, section 6):
- for large n if ν(G) ≥ γn² with a fixed γ > 0;
- for every n if 16e(G)² ≥ 3n⁴ (Meng and Liu, github.com/swat22544/tuza-split-graphs), also for the number b(G) of edges to delete to make G bipartite;
- for n ≥ 1153 if 2e(G) ≥ C(n,2) + 2ν(G) + 1 (Traverso Gianini, doi 10.5281/zenodo.25457087), also for b(G). Because e(F ∨ Y) − ν(F ∨ Y) ≥ |F||Y|, this covers every join with (|F| − |Y|)² < n, for arbitrary F and Y.

An earlier version of this text did not mention the last two.

The conjecture itself stays open.

Files: `PROOF.md` (statements, proof, sources, limits), `body.md` (short text), `src/check.py` and `src/small.py` (brute-force tests on small graphs; not part of the proof), `run_all.sh` (runs them, Python 3 with the standard library only, about 1 minute), `logs/`, `NOTES.md` (searches and doubts).

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it. It is not formalized.
