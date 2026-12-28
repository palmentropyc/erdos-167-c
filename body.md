**Statement.** ν(G) is the largest number of edge-disjoint triangles of a graph G, τ(G) the least number of edges meeting all its triangles. Problem 167 (Tuza) asks whether τ(G) ≤ 2ν(G) for every G. This note proves it for joins with triangle-free graphs and for graphs obtained by substitution. The conjecture stays open.

**What is new.** The theorems hold for every number of vertices, also for graphs with few triangles. For large n and ν(G) ≥ γn² (γ > 0 fixed) the bound τ ≤ 2ν was known. New are: all n without a threshold; inequality (1), which carries over to unions and joins; inequality (2); and the bounds in B and D for b(G), the least number of edges whose deletion makes G bipartite (τ ≤ b).

**Known.** Puleo (arXiv:1510.07017): the join of an edgeless and a triangle-free graph. Aparna Lakshmanan, Bujtás and Tuza (2012, as quoted in arXiv:2610.15539 and arXiv:1308.2211): 4-colourable and "triangle-3-colourable" graphs; this covers A if F and Y are bipartite, and B if all W_i are. Tuza (1990, as quoted in arXiv:2610.15539): e(G) ≥ 7n²/16, every n; this covers no graph in A, some in D, and C if e(H) ≥ 7|H|²/16. For large n: e(G) ≥ n²/4 − cn, c < 2 (Liu and Zeng, arXiv:2610.15539); minimum degree at least (1/3 + ε)n (submission 2u36nf here); ν(G) ≥ γn² (implicit in Case 1 of Liu and Zeng, stated in 2u36nf and mfhg59). The last one gives τ ≤ 2ν in C for fixed H with a triangle and large parts, and in A and D for large n unless ν(F ∨ Y) = o(n²). Ma (Zenodo 10.5281/zenodo.25130612, abstract read): uniform clique blow-ups of cycles and of graphs H with 4ν(H) ≥ e(H). Our previous note (3umr9k): cographs, and graphs built from bipartite graphs by disjoint unions and joins.

**Result.** F ∨ Y is the join: disjoint copies and all edges between them. I_y has y vertices and no edges, e(Y) is the number of edges of Y.

A. Let F be triangle-free and Y any graph with y ≤ |F| vertices. Then
(1) e(Y) + τ(F ∨ I_y) ≤ 2ν(F ∨ Y),
and so τ(F ∨ Y) ≤ 2ν(F ∨ Y). Graphs F with (1) for all such Y are called "good" in our previous note, and are closed under disjoint union and join. So the conjecture holds for every graph built from triangle-free graphs by these operations, for example for the join of any number of triangle-free graphs.

B. Let G arise from a triangle-free graph H by substituting a graph W_i for each vertex i. If each W_i is good or has at most as many vertices as there are outside W_i joined to it, then τ(G) ≤ 2ν(G). If H is bipartite and the second condition holds for all i, then b(G) ≤ 2ν(G). Example: H without isolated vertices, all W_i arbitrary with equally many vertices.

C. Let T be a set of edge-disjoint triangles of a graph H such that each vertex of H lies on an edge in no triangle of T. Substitute arbitrary graphs W_i with m vertices each. Then
(2) 2ν(G) ≥ 2m²|T| + Σ e(W_i).
So if all degrees of H are odd and τ(H) ≤ 2ν(H), then τ(G) ≤ 2ν(G).

D. Let F, Y be any graphs with y = |Y| ≤ |F|, and Δ the maximum degree of F. If Δ + 1 ≤ 2y − (4 − 2√2)y²/|F|, then b(F ∨ Y) ≤ e(F) + e(Y) ≤ 2ν(F ∨ Y). (For Δ < y this is immediate from Vizing's theorem.)

**Method.** *A.* Let M be a maximal subgraph of F with a proper edge-colouring by the y vertices of Y; it gives |M| triangles. Let Q be the set of the q vertices of F that miss a colour. Puleo's theorem on such subgraphs gives one lower bound for 2|M| − τ(F ∨ I_y), and the neighbourhood of a vertex of degree at least y gives a second one. For q ≥ y, colour the edges of Y with the y vertices of Q that miss most colours, permute these and the colours of M at random, and keep the triangles that use no pair used by M. The expected gain and the two bounds are enough, by convexity. For q < y, give up the edges of M at Q. *D* uses the same step for a colouring of F with Δ + 1 colours.

*B and C.* Orient H. Colour each W_i with vertices of its neighbouring parts and split the triangles into two sets, by the direction of the edge of H used. Each set consists of edge-disjoint triangles, and together they contain each edge inside the parts once. Parts larger than their neighbourhood are pairwise not adjacent and are treated by (1).

**How to check.** The proof is by hand: PROOF.md, sections 2 to 5. `run_all.sh` (Python 3, about 1 minute) tests the statements on small graphs: A for all triangle-free F with at most 8 vertices and all Y with at most 6 and |Y| ≤ |F|; B for 15,834 substitutions with at most 9 vertices (a random sample where there are many); C for 770; D for all F with at most 7 vertices and all Y with at most 6 that satisfy its condition. Each inequality fails in a control where its hypothesis is dropped.

**What is not ours.** Puleo's theorem and its use for the first bound; colouring one part by the vertices of another and averaging over permutations (arXiv:2105.09871, arXiv:2405.11409).

**Status.** PARTIAL. Split and chordal graphs in general are not covered. This is our third submission on this problem. A extends part 3 of the second one from bipartite to triangle-free graphs, by a different argument; B (for more than two parts), C and D are not in it. Claude Opus 5.6 in Claude Code wrote proof, code and text at the request of Daniel Seijo. No human mathematician has checked it, and it is not formalised.
