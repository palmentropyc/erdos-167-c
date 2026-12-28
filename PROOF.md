# Tuza's conjecture: joins with triangle-free graphs, and substitution into triangle-free graphs

## 1. Statements

Graphs are finite and simple. ν(G) is the largest number of edge-disjoint triangles of G, τ(G) the least number of edges meeting all its triangles, b(G) the least number of edges whose deletion makes G bipartite; τ(G) ≤ b(G). e(G) is the number of edges, |G| the number of vertices. F ∨ Y is the join (disjoint copies and all edges between them), I_y the graph with y vertices and no edges. Erdős Problem 167 (Tuza's conjecture) asks whether τ(G) ≤ 2ν(G) for every G.

As in our earlier note on this problem ("Tuza's conjecture for cographs, …", folder `167-b`), F is called *good* if

  (1) e(Y) + τ(F ∨ I_y) ≤ 2ν(F ∨ Y) for every graph Y with y = |Y| ≤ |F|.

Since τ(F ∨ Y) ≤ e(Y) + τ(F ∨ I_y), a good graph F satisfies τ(F ∨ Y) ≤ 2ν(F ∨ Y) for *every* graph Y with |Y| ≤ |F|, and in particular τ(F) ≤ 2ν(F).

**Theorem A.** Every triangle-free graph is good. So if F is triangle-free and Y is any graph with |Y| ≤ |F|, then τ(F ∨ Y) ≤ 2ν(F ∨ Y).

The earlier note shows that disjoint unions and joins of good graphs are good, and, by computer, that all graphs with at most 7 vertices are good. Hence:

**Corollary.** Every graph obtained from triangle-free graphs by disjoint unions and joins, in any order and number, is good and satisfies τ ≤ 2ν. In particular this holds for the join of any number of triangle-free graphs of any sizes. (By computer, graphs with at most 7 vertices can be used as starting pieces as well.)

Let H be a graph with vertices 1, …, h and W_1, …, W_h non-empty graphs. H[W_1, …, W_h] is the graph obtained by substituting W_i for the vertex i: take disjoint copies of the W_i, and all edges between W_i and W_j when ij is an edge of H. Put n_i = Σ_{j ~ i} |W_j|, the number of vertices outside W_i that are joined to W_i.

**Theorem B.** Let H be triangle-free, and suppose that for each i the graph W_i has at most n_i vertices or is good. Then G = H[W_1, …, W_h] satisfies τ(G) ≤ 2ν(G). If H is bipartite and |W_i| ≤ n_i for all i, then b(G) ≤ 2ν(G).

If |W_i| ≤ n_i, nothing else is assumed about W_i. For example, if H is triangle-free without isolated vertices, then τ(G) ≤ 2ν(G) whenever all W_i have the same number of vertices, whatever graphs they are.

**Theorem C.** Let T be a set of edge-disjoint triangles of a graph H such that every vertex of H lies on an edge of H that is in no triangle of T. If all W_i have the same number m of vertices, G = H[W_1, …, W_h] satisfies

  2ν(G) ≥ 2m²|T| + Σ_i e(W_i).

So, if in addition τ(H) ≤ 2|T|, then τ(G) ≤ 2ν(G). In particular, *if all degrees of H are odd and τ(H) ≤ 2ν(H), then τ(G) ≤ 2ν(G) for all graphs W_1, …, W_h with equally many vertices.*

In the last theorem both graphs are arbitrary.

**Theorem D.** Let F and Y be graphs with y = |Y| ≤ |F|, y ≥ 1, and let Δ be the maximum degree of F. If

  (5) Δ + 1 ≤ 2y − (4 − 2√2)·y²/|F|,

then e(F) + e(Y) ≤ 2ν(F ∨ Y), and so b(F ∨ Y) ≤ 2ν(F ∨ Y). For example this holds if |F| ≥ (4 − 2√2)y² and Δ ≤ 2y − 2.

(4 − 2√2 = 1.1715… If Δ + 1 ≤ y the inequality is immediate from Vizing's theorem; the content is the range of Δ between y and almost 2y.)

## 2. Tools

**(T1)** A graph with m vertices has a proper edge-colouring with at most m colours. (Vizing; or restrict a colouring of K_m.)

**(T2)** Let A, B be disjoint vertex sets of a graph G with all edges between them present, and let the edges of a graph L ⊆ G[A] be properly coloured with elements of B. The triangles {a, a′, w}, for aa′ an edge of L of colour w, are edge-disjoint. Between A and B they use exactly the pairs aw for which some edge of L at a has colour w. We say that L is *coloured by B*. In particular ν(G) ≥ e(G[A]) if |A| ≤ |B|, by (T1).

**(T3)** (Puleo, Discrete Math. 340 (2017) 1573–1580, arXiv:1510.07017, Theorem 1.3, for simple graphs.) Let M be a subgraph of F that has a proper edge-colouring with y colours and is maximal with this property. Let Q be the set of vertices v with d_M(v) < y. Then every v ∈ Q has at most d_M(v) neighbours in Q (neighbours in F).

**(T4)** Let F be triangle-free and R ⊆ V(F). Then τ(F ∨ I_y) ≤ y|R| + e(F − R). (Every triangle of F ∨ I_y consists of a vertex of I_y and an edge of F. It is met by the edges between I_y and R or by the edges of F − R.)

## 3. Proof of Theorem A

Let F be triangle-free, f = |F|, and let Y be a graph with y = |Y| ≤ f. If y = 0 both sides of (1) are 0. Let y ≥ 1.

**Small degrees.** If all degrees of F are at most y − 1, then F has a proper edge-colouring with y colours (Vizing), so ν(F ∨ Y) ≥ e(F) ≥ τ(F ∨ I_y) by (T2) and (T4) with R empty. Also ν(F ∨ Y) ≥ e(Y), because y ≤ f. Adding the two gives (1).

From now on F has a vertex u of degree at least y. Its neighbourhood contains no edge.

**Two bounds for τ.** Let M be a maximal subgraph of F with a proper y-edge-colouring, and fix such a colouring with the vertices of Y as colours. Let P be the set of vertices with d_M(v) = y and Q the rest, q = |Q|, S = Σ_{v∈Q} d_M(v). Then 2|M| = y(f − q) + S. By (T3), 2e(F[Q]) ≤ S. By (T4) with R = P, τ(F ∨ I_y) ≤ y(f − q) + S/2, so

  (2) 2|M| − τ(F ∨ I_y) ≥ S/2.

By (T4) with R the complement of y neighbours of u, τ(F ∨ I_y) ≤ y(f − y), so

  (3) 2|M| − τ(F ∨ I_y) ≥ S − y(q − y).

**Case q < y.** Take a proper edge-colouring of Y with y colours, and let L consist of its q largest classes, so e(L) ≥ (q/y)e(Y). Colour L by Q. The edges of M with both ends in P are at least |M| − S in number; they stay coloured by V(Y). The first family uses pairs between Q and Y, the second pairs between P and Y, so all these triangles are edge-disjoint, and ν(F ∨ Y) ≥ |M| − S + (q/y)e(Y). Also ν(F ∨ Y) ≥ |M|. Adding, and using (3),

  2ν(F ∨ Y) ≥ 2|M| − S + (q/y)e(Y) ≥ τ(F ∨ I_y) + y(y − q) + (q/y)e(Y).

Since e(Y) ≤ y²/2, we have y(y − q) ≥ (1 − q/y)e(Y), and (1) follows.

**Case q ≥ y.** If y = 1, then e(Y) = 0 and (1) follows from ν(F ∨ Y) ≥ |M| and (2). Let y ≥ 2. For v ∈ Q let A_v ⊆ V(Y) be the set of colours that do not occur at v, and a_v = |A_v| = y − d_M(v) ≥ 1. Let Q′ consist of y vertices of Q with the largest values a_v. Take a proper edge-colouring of Y with y classes, some possibly empty, and assign the classes to the vertices of Q′ by a random bijection. Independently, permute the names of the colours of M by a random permutation of V(Y). For each edge ww′ of Y, let v be the vertex that received its class, and take the triangle {w, w′, v} if w and w′ both lie in A_v (after the permutation). These triangles are edge-disjoint, and they use no pair used by the triangles of M. A given edge ww′ is taken with probability

  (1/y) Σ_{v∈Q′} a_v(a_v − 1)/(y(y − 1)).

So for some choice at least e(Y) times this number of triangles are added to the |M| triangles of M. Put θ = e(Y)/(y(y−1)/2) ≤ 1, and let a = (1/q) Σ_{v∈Q} a_v = y − S/q, so 1 ≤ a ≤ y. The average of a_v over Q′ is at least a, and t(t − 1) is convex, and increasing for t ≥ 1/2. So

  2ν(F ∨ Y) ≥ 2|M| + θ·(1/y)Σ_{v∈Q′} a_v(a_v − 1) ≥ 2|M| + θ a(a − 1).

Let D = 2|M| − τ(F ∨ I_y). We need D + θa(a − 1) ≥ e(Y) = θ y(y − 1)/2. As D ≥ 0 by (2) and θ ≤ 1, it is enough that

  (4) D + a(a − 1) ≥ y(y − 1)/2.

Since S = q(y − a), (2) and (3) say D ≥ q(y − a)/2 and D ≥ y² − qa. Take the first with weight 2a/(y + a) and the second with weight (y − a)/(y + a). The terms with q cancel:

  D ≥ y²(y − a)/(y + a).

So (4) follows from y²(y − a)/(y + a) + a(a − 1) ≥ y(y − 1)/2. Multiply by 2(y + a) and put α = a/y ∈ (0, 1]. The difference of the two sides becomes

  y³ g(α) + y² k(α), where g(α) = 1 − 3α + 2α² + 2α³ and k(α) = (1 − 2α)(1 + α).

We use α³ ≥ (3/4)α − 1/4, which is (α − 1/2)²(α + 1) ≥ 0. First, g(α) ≥ 1/2 − (3/2)α + 2α² > 0, because the discriminant 9/4 − 4 is negative. If α ≤ 1/2, then k(α) ≥ 0 and the sum is positive. If α > 1/2, then y ≥ 2 gives

  y³g(α) + y²k(α) ≥ y²(2g(α) + k(α)) = y²(3 − 7α + 2α² + 4α³) ≥ y²(2 − 4α + 2α²) = 2y²(1 − α)² ≥ 0.

This proves (4), and Theorem A. ∎

## 4. Proof of Theorems B and C

**Lemma 1.** Let H be a graph, G = H[W_1, …, W_h], and U a set of vertices i of H with |W_i| ≤ n_i. Then there are two sets of edge-disjoint triangles of G that together contain at least Σ_{i∈U} e(W_i) triangles, all of the form: an edge inside W_i with i ∈ U and a vertex of W_j with j ~ i. In particular 2ν(G) ≥ Σ_{i∈U} e(W_i).

*Proof.* Orient the edges of H arbitrarily. For i ∈ U properly colour the edges of W_i with at most |W_i| ≤ n_i colours, and take as colours different elements of the union of the W_j with j ~ i. The first set consists of the triangles {a, a′, w} for all i ∈ U and all edges aa′ of W_i whose colour w lies in a W_j with i → j, the second set in the same way with j → i. Each edge inside a W_i, i ∈ U, is in exactly one of these triangles. In the first set, a pair aw with a ∈ W_i, w ∈ W_j, i → j, is used only by the colouring of W_i, and there at most once. So the triangles of the first set are edge-disjoint, and similarly for the second. ∎

**Proof of Theorem B.** Let L be the set of i with |W_i| > n_i. If i, j ∈ L were adjacent, |W_i| > n_i ≥ |W_j| > n_j ≥ |W_i|, a contradiction. So L is an independent set of H, and W_i is good for i ∈ L. Let R be the set of vertices outside L with a neighbour in L, and U the set of the other vertices outside L. For each j ∈ R choose one neighbour i(j) ∈ L.

*Packing.* For i ∈ L let Y_i be the graph on the union of the W_j, j ~ i, whose edges are the edges of the W_j with i(j) = i. It has n_i < |W_i| vertices, so (1) gives

  Σ_{j: i(j) = i} e(W_j) + τ(W_i ∨ I_{n_i}) ≤ 2ν(W_i ∨ Y_i).

The graphs W_i ∨ Y_i, i ∈ L, are edge-disjoint subgraphs of G. They have no edge inside a W_j with j ∈ U and no edge between W_j and W_k with j, k ∉ L. No vertex of U has a neighbour in L, so Lemma 1 for the subgraph of H induced on R ∪ U, with the set U, gives a graph G′ ⊆ G, consisting of the edges inside the W_j with j ∈ U and the edges between W_j and W_k with j, k ∉ L, that has 2ν(G′) ≥ Σ_{j∈U} e(W_j). It is edge-disjoint from all W_i ∨ Y_i. Adding up,

  2ν(G) ≥ Σ_{j∉L} e(W_j) + Σ_{i∈L} τ(W_i ∨ I_{n_i}).

*Cover.* H has no triangle, so every triangle of G has two vertices in some W_i and the third in W_i or in a W_j with j ~ i. Delete all edges inside the W_j with j ∉ L. Every remaining triangle has an edge inside some W_i with i ∈ L; its third vertex lies in W_i or in a W_j with j ~ i. So it is a triangle of the join of W_i with the edgeless graph on the union of the W_j, j ~ i, and τ(W_i ∨ I_{n_i}) further edges meet all of these. Hence τ(G) is at most the right side above.

If H is bipartite and L is empty, deleting all edges inside the W_i leaves a bipartite graph, so b(G) ≤ Σ e(W_i) ≤ 2ν(G) by Lemma 1. ∎

**Proof of Theorem C.** A triangle ijk of T gives the complete tripartite graph on W_i, W_j, W_k, whose edges split into m² triangles (a Latin square of order m). So T gives m²|T| edge-disjoint triangles, which use only edges between W_i and W_j with ij in a triangle of T. Let H′ be H without the edges of the triangles of T. Each vertex of H′ has a neighbour, so n_i ≥ m = |W_i| holds in H′[W_1, …, W_h] for every i. Lemma 1 for H′ with U = V(H) gives two sets of triangles, which together contain Σ e(W_i) triangles and use only edges inside the W_i and edges between W_i and W_j with ij an edge of H′. Add the m²|T| triangles to each of the two sets. This proves the inequality.

For the cover, let X be a set of τ(H) edges meeting all triangles of H. Delete the m²τ(H) edges between W_i and W_j for ij ∈ X and all edges inside the W_i. The rest is H − X with every vertex replaced by m vertices without edges, which has no triangle. So τ(G) ≤ m²τ(H) + Σ e(W_i) ≤ 2m²|T| + Σ e(W_i) ≤ 2ν(G).

If all degrees of H are odd, take T with |T| = ν(H). The triangles of T cover an even number of edges at each vertex, so at least one edge at each vertex is left. ∎

## 5. Proof of Theorem D

Put f = |F| and k = Δ + 1. After deleting the edges inside F and inside Y the graph F ∨ Y is bipartite, so b(F ∨ Y) ≤ e(F) + e(Y).

If k ≤ y, then F has a proper edge-colouring with y colours, and ν(F ∨ Y) ≥ e(F), ν(F ∨ Y) ≥ e(Y) by (T2). If y = 1, then (5) gives k < 2, so k ≤ y. Let now k > y ≥ 2.

Take a proper edge-colouring of F with k colours (Vizing) and a proper edge-colouring of Y with y classes, some possibly empty. Choose, independently and uniformly at random, an injective map from V(Y) to the k colours, and an injective map from the y classes to V(F). For an edge aa′ of F whose colour belongs to w ∈ V(Y) take the triangle {a, a′, w}. For an edge ww′ of Y whose class belongs to v ∈ V(F) take the triangle {w, w′, v} if none of the two colours that belong to w and w′ occurs at v. All these triangles are edge-disjoint. The expected number of triangles of the first kind is (y/k)e(F). For a given edge ww′ of Y, the vertex v is uniform in V(F) and the two colours are a uniform ordered pair of different colours, independent of v. So the triangle is taken with probability

  π = (1/f) Σ_{v∈V(F)} (k − d(v))(k − d(v) − 1)/(k(k − 1)),

where d(v) is the degree in F. Hence 2ν(F ∨ Y) ≥ (2y/k)e(F) + 2πe(Y), and it is enough to show

  (6) e(F)(2y − k)/k ≥ (1 − 2π)e(Y).

Let x = 2e(F)/(fk), the average degree of F divided by k, so 0 ≤ x < 1. By convexity of t(t − 1),

  π ≥ (k − kx)(k − kx − 1)/(k(k − 1)) = (1 − x)² − x(1 − x)/(k − 1).

By (5) the left side of (6) is fx(2y − k)/2 ≥ (2 − √2)y²x ≥ 0. So (6) is clear if 1 − 2π ≤ 0. Otherwise use e(Y) ≤ y(y − 1)/2 and k − 1 ≥ y. Twice the right side of (6) is at most

  y(y − 1)(4x − 2x² − 1) + 2x(1 − x)y(y − 1)/(k − 1) ≤ y(y − 1)(4x − 2x² − 1) + 2x(1 − x)(y − 1).

Subtracting this from (4 − 2√2)y²x gives

  y²(√2x − 1)² − y(1 − 2x) + 2x(1 − x).

This is ≥ 0 if x ≥ 1/2. If x < 1/2, then y ≥ 2 shows that it is at least y(2(√2x − 1)² − 1 + 2x) = y(4x² − (4√2 − 2)x + 1), which is positive because the discriminant (4√2 − 2)² − 16 = 20 − 16√2 is negative. ∎

## 6. What was known, and what is not ours

- Puleo (arXiv:1510.07017, Theorem 1.9): τ(I_k ∨ F) ≤ 2ν(I_k ∨ F) for F triangle-free and every k ≥ 1. Theorem A has any graph Y with at most |F| vertices in the place of I_k. For Y without edges it gives nothing new, and for |Y| > |F| it says nothing. The proof uses Puleo's theorem (T3) in the same way for the bound (2). New are the second bound (3), the random overlay of a colouring of Y, and the combination of the two.
- Colouring the edges of one part by the vertices of another, and averaging over permutations, are known tools (arXiv:2105.09871, arXiv:2405.11409).
- Our note `167-b` has bipartite graphs in the place of the triangle-free graphs of Theorem A, and contains the closure under disjoint union and join used in the Corollary. Theorems A to D do not depend on it, except that Theorem B can be applied to more graphs W_i with |W_i| > n_i when more good graphs are known.
- Clique blow-ups: Ma (Zenodo 10.5281/zenodo.25130612, abstract read) states the conjecture for H[K_a, …, K_a] when 4ν(H) ≥ e(H), and for all powers of cycles in the place of H, so for uniform clique blow-ups of cycles too. Theorems B and C allow arbitrary graphs W_i, and Theorem B different sizes; the conditions on H are different.
- For Theorem D we found no earlier statement for two arbitrary graphs and all n. (If |F| = |Y|, the inequality e(F) + e(Y) ≤ 2ν(F ∨ Y) holds without any condition, by (T2).)
- Dense graphs. Tuza (Graphs Combin. 6 (1990), as quoted in arXiv:2610.15539) proved the conjecture for every n when e(G) ≥ 7n²/16. Meng and Liu (github.com/swat22544/tuza-split-graphs, manuscript of 17 December 2026, Theorem A) state more: b(G) ≤ 2ν(G) for every n when 16e(G)² ≥ 3n⁴, that is e(G) ≥ (√3/4)n², √3/4 = 0.43301…. This covers Theorem C for all m when 16e(H)² ≥ 3h⁴ (for example H = K_h with h ≥ 8), and the densest graphs of Theorems A, B and D, for example F complete bipartite with equal sides and Y complete, |Y| = |F| ≥ 28. For large n three conditions are known to be enough: e(G) ≥ n²/4 − cn with a fixed c < 2 (Liu and Zeng, arXiv:2610.15539, Theorem 1.3); minimum degree at least (1/3 + ε)n (submission 2u36nf on this problem's page); and ν(G) ≥ γn² for a fixed γ > 0. The last one is implicit in Case 1 of the proof of Liu and Zeng, which does not use their condition on e(G); it is stated in 2u36nf and proved in step 1 of submission mfhg59. It gives τ ≤ 2ν in Theorem C for each fixed H with a triangle and all m ≥ m₀(H), whatever the W_i are, and in Theorems A and D for large n unless ν(F ∨ Y) = o(n²).
- Joins with nearly equal parts. Traverso Gianini ("Triangle packing and an explicit bipartization bound", Zenodo 10.5281/zenodo.25457087, 20 December 2026, Theorem 2) states: if n ≥ 1153 and 2e(G) ≥ C(n,2) + 2ν(G) + 1, then b(G) ≤ 2ν(G). Let G = F ∨ Y with |F| = f, |Y| = y, n = f + y. A triangle of G has an edge in F or in Y, so ν(G) ≤ e(F) + e(Y) and e(G) − ν(G) ≥ fy. Now 2fy − C(n,2) = (n − (f − y)²)/2, and (f − y)² has the same parity as n; so the condition holds whenever (f − y)² < n. Hence for n ≥ 1153 and (f − y)² < n this theorem gives b(F ∨ Y) ≤ 2ν(F ∨ Y) for all graphs F and Y, without the hypotheses of Theorems A and D. (For f = y this follows for every n from (T2), see above.) Since a graph obtained by substitution into a complete bipartite graph is a join, the same holds there for Theorem B. Moreover ν(G) ≤ e(G)/3, so the condition also holds when e(G) ≥ 3n²/8 (n ≥ 1153); this covers Theorem C when e(H) ≥ 3h²/8 and hm ≥ 1153.
- We read the statements of Meng and Liu and of Traverso Gianini, not their proofs. According to the authors, the first is proved in Lean, and the second rests on a written proof with rational certificates. We did not run either.
- What remains new next to these results: inequality (1) in Theorem A, which is what the closure under unions and joins needs; the inequality of Theorem C; the inequality e(F) + e(Y) ≤ 2ν(F ∨ Y) in Theorem D; and the conclusions τ ≤ 2ν (Theorems A to D) and b ≤ 2ν (Theorems B and D) outside the ranges above, that is, for graphs that satisfy none of the density conditions, and for joins with n ≤ 1152 or (f − y)² ≥ n among them.
- Aparna Lakshmanan, Bujtás and Tuza (Graphs Combin. 28 (2012) 381–392; not opened) proved the conjecture for 4-colourable graphs (as quoted in arXiv:2610.15539, Lemma 2.2) and, more generally, for "triangle-3-colourable" graphs (as quoted in arXiv:1308.2211), which we understand as: the edges have a colouring with three colours in which every triangle gets all three. The first covers Theorem A when F and Y are bipartite. The second covers Theorem B when all W_i are bipartite: give the edges inside the parts colour 1, and an edge between two parts colour 2 or 3 according to whether its ends lie on sides of the same name or not.
- Part 2 of `167-b` (Theorem 1 there) covers the bound for τ in Theorem C when every component of the complement of H has at most h/2 vertices (K_4, K_6, K_{3,3}, …).

## 7. Limits

- Theorem B gives τ(G) ≤ 2ν(G), not that G is good. For H = K_2 goodness is true (`167-b`, Theorem 2(c)); its proof rests on the three-part lemma there, which is much harder than Lemma 1; for general H it is open here.
- In Theorem C the condition on T cannot be dropped from the first inequality: for H = K_3, T = {H}, m = 2 and W_i = K_2 it would say 2ν(K_6) ≥ 11, but ν(K_6) = 4.
- Nothing is said about a graph whose modules are all trivial, unless it is triangle-free or has at most 7 vertices. In particular split graphs and chordal graphs are not treated in general. For split graphs Hicks ("Tuza's conjecture for split graphs", hexagonmath.org/pdf/2612.03200v1, Theorem 1) claims τ ≤ 2ν for all of them; we read the statement, not the proof.
