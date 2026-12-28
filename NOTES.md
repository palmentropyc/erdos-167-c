# 167-c - working notes

Earlier folders: 167 (submission b9d16o: at most 12 vertices, surfaces) and 167-b (cographs; good graphs; closure under disjoint union and join; bipartite graphs are good). This note uses from 167-b only the definition of good and, for the Corollary, the closure theorem.

## Route
1. Question: is every triangle-free graph good? Puleo's Theorem 1.9 is the case Y = I_k and leaves the slack S/2. Not enough for e(Y) alone when many vertices of F have few missing colours.
2. Second bound: the neighbourhood of a vertex of degree >= y is independent. With it the case q < y is immediate.
3. For q >= y: overlay a colouring of Y on the missing colours, at random. Asymptotically there is room (about 0.08 y^2 at the worst point), and the lower-order terms turn out to be harmless for all y >= 2.
4. Substitution: orientation of the quotient and its reverse.

5. The overlay also works for arbitrary F if few colours are lost: Theorem D.

## Tried and not used
- Goodness of H[W_1,...,W_h] for triangle-free H. For H = K_2 it is the three-part lemma of 167-b. The general case would need a common generalisation of that lemma and Theorem A. Not solved.
- Split graphs: see the related records below; nothing proved here.

## Sources opened
- arXiv 1510.07017 (Sections 1 and 4), 2105.09871, 2405.11409. Zenodo 25130612 (abstract). The 16 submissions on the page of Problem 167, searched for blow-up, lexicographic, substitution, module, triangle-free, split, chordal.
- Split graphs, from repository descriptions and abstracts: rolottr/erdos-167-split-tuza (clique part at most 10), Ovidio1988/Erdos-167-Tuza (outside degree at most four), Zenodo 25457087 (clique part at least 1153; its general Theorem 2 was overlooked here, see the end of this file), Zenodo 25423106 (fractional). hansololz/math campaigns/erdos167-three-mul: Lean lemmas, main theorem open.

- Liu and Zeng, arXiv 2610.15539: Theorem 1.3, Lemma 2.2 and the whole of Case 1 read; Case 1 uses only that nu(G) is at least a constant times n^2, not the condition on e(G). Submissions 2u36nf and mfhg59 (step 1): pages read for the statement nu >= gamma n^2. arXiv 1308.2211 (introduction) for the "triangle-3-colourable" graphs of Aparna Lakshmanan, Bujtas and Tuza. Crossref for the journal data of that paper.
- Not opened: Tuza 1990; Aparna Lakshmanan, Bujtas and Tuza 2012. The meaning of "triangle-3-colourable" (every triangle gets all three colours) is our reading of the term; no definition was read.

## Searches (28 December 2026)
- ops/mm.py 167: open for partials, 13 counted. ops/ghprior.sh 167 with "Tuza triangle-free join" and "Tuza blow-up lexicographic".
- arXiv API: Tuza with "lexicographic product" (0), "blow-up" (1, unrelated), blowup (0), "triangle-free" (16), substitution (0), "split graphs" (5); "edge-colorable subgraph" with triangle (1, Puleo). One query ("triangle packing" with "triangle-free" and join) answered HTTP 429 and was not completed.
- For Theorem D: arXiv API, Tuza with "universal vertices" (0), "dominating vertex" (0), "maximum degree" (13, titles read: none about joins); "triangle packing" with "triangle-free" (3, unrelated). DataCite: Tuza with "universal vertex", "odd degrees", "modular decomposition" (2, unrelated).
- DataCite: Tuza with blow-up*, lexicographic, substitution, module* (17); Tuza with "triangle-free" and join or packing (12). Nothing on arbitrary graphs in the place of vertices, nothing on joins with a triangle-free graph beyond Puleo.

## Doubts
- How much was known: for large n and nu(G) >= gamma n^2 the conclusion tau <= 2 nu is known (see PROOF.md, section 6). This covers Theorem C for fixed H with a triangle and large parts, and Theorems A and D for large n unless nu = o(n^2). All W_i bipartite in Theorem B: known from 2012.
- Point to attack first: section 3, case q >= y (probability that an edge of Y is kept, and the choice of Q'), and in Theorem B the claim that the subgraphs W_i v Y_i and G' are edge-disjoint.
- Theorem A contains "bipartite graphs are good" of 167-b as a special case.
- The proofs were reread once from the start by their author after writing; one sentence of section 6 corrected, no gap found.

## Review before publication (28 December 2026)
A second instance of the same model, with no access to the discussion, rederived Theorems A to D, Lemma 1 and all inequalities, checked (T3) in Puleo's paper, and wrote its own programs before it opened src/: Theorem A for 68,609,927 pairs (|F| up to 11), Theorem B for 491,624 substitutions with at most 10 vertices, Theorem C for 347,922 (parts with 2 to 4 vertices), Theorem D for 43,792,877 pairs, and random larger cases. Verdict: correct, no gap. It did not rederive the parity cases of 167-b, on which only the Corollary of Theorem A depends, and it did not open the papers of 1990 and 2012. Eight of its nine changes to src/ are rejected by the tests; the ninth (|Y| = |F| + 1 in Theorem A for |F| <= 5) passes because the inequality is true there.

Changed after it: PROOF.md, section 6 (a false sentence on submission 2u36nf replaced; credits to Tuza 1990, Aparna Lakshmanan, Bujtas and Tuza 2012, Liu and Zeng, 2u36nf, mfhg59 and 167-b; what remains new) and two sentences of section 7; body.md rewritten; one paragraph in README.md; the description of part (B) in src/check.py and in its output line. The mathematics is unchanged.

Found after the first publication of this text (28 December 2026, second search for prior work): Traverso Gianini, Zenodo 25457087, Theorem 2, is a theorem on arbitrary graphs with n >= 1153 vertices, not only on split graphs. It covers all joins with (|F|-|Y|)^2 < n and so part of Theorems A and D. The first version did not say this. Also added: Meng and Liu (swat22544/tuza-split-graphs, Theorem A) and Hicks (hexagonmath.org 2612.03200). Changed: "What is new", "Known", "How to check" (shortened) and "Status" in body.md, one paragraph of README.md, section 6 and the last sentence of section 7 of PROOF.md. The theorems and proofs are unchanged. These changes were not read by a referee; a second instance checked only the deduction for joins.

Searches of that day: GitHub repositories with "tuza conjecture", "tuza triangles", "triangle cover packing", "tuza join", "puleo tuza", "erdos 167"; DataCite with Tuza, conjecture, join. Opened, nothing on joins or substitution seen: shiruilin2026/tuza-conjecture, KleinRose-dev/Tuza-Research-Archive (searched for these words), tanoy2k/erdos-167-lean4-bounds (README), ifncao/tuza-conjecture-bounds (README), Zenodo 25644824 (abstract).
