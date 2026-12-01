# Q4953: cutoff for every power-biased generalized one-sided transposition shuffle

**Result.** Yes. For every fixed real α and fixed colour modulus r≥1 there is total variation cutoff at T_n log n, where T_n is the scale in the question. The estimates for lifting the uncoloured walk are in fact uniform in the modulus r.

**Source.** Oliver Matheau-Raven, *Random walks on the symmetric group: cutoff for one-sided transposition shuffles* (2020), Conjecture 4.5.8 [printed p. 138/PDF p. 150](https://etheses.whiterose.ac.uk/id/eprint/28076/1/OMatheauRavenThesis.pdf#page=150), which asks whether the biased shuffle “exhibits a cutoff in total variation distance at time” T_n log n when w(j)=j^α. The preceding definition uses same-colour increments at distinct chosen positions and one increment for a coincident position. See also [Deng–Tan v2](https://arxiv.org/html/2211.10462v2) for the later presentation and the fixed-modulus unbiased result.

Let N=∑_{j=1}^n j^α. Independently each step selects (i,j) with 1≤i≤j≤n and probability j^{α−1}/N. Under the wreath-product convention (v,σ)(v',σ')=(v+σv',σσ'), the increment is (k(e_i+e_j),(ij)) when i<j and (k e_j,id) otherwise, independently uniform k∈Z/r. The time scale is T_n=N/n^α for α≤1 and T_n=N/(∑_j j^{α−1}) for α≥1.

## 1. A schedule criterion for exactly uniform colours

Condition on the entire schedule of index pairs, not on the colours. Let σ_u be the product of the first u scheduled transpositions. A step at time u contributes k times e_{σ_{u−1}(i)}+e_{σ_{u−1}(j)}, or k times the singleton e_{σ_{u−1}(j)} for a coincident pair. The conditional colour vector is uniform on the image of the linear map from the independent step colours, because each fibre of a homomorphism between finite abelian groups has the same size.

Build two graphs: the raw graph places an edge at each sampled pair of distinct raw positions (and marks a loop at a coincident position), and the relabelled graph places the edge or loop after applying σ_{u−1} to its indices. After every step the partitions into connected components of these graphs agree, ignoring loops for connectivity. To see this, σ_{u−1} is a product of earlier raw transpositions, each of which acts within an earlier raw component. Therefore it preserves every current raw component, independently of what happens to individual positions. Each next edge consequently joins the same two components in both graphs, or stays within one in both. This proves the assertion by induction.

If the final raw graph is connected and at least one loop was sampled, the relabelled graph is connected and also has a loop. The loop gives a unit vector in the image. Along an edge, subtract an already available endpoint vector from its two-endpoint sum to get the other endpoint vector. Connectivity gives every standard basis vector over Z/r; no division or primality assumption is used. The conditional colours are then uniform on (Z/r)^n.

Write d_r(t) and d_1(t) for total variation from uniform in the coloured and projected walks. The uniform law on the wreath product has independent uniform colours and permutation. Comparing the joint law first to its actual permutation marginal times independent uniform colours, and using conditional uniformity on the good schedules, gives
```
d_1(t) ≤ d_r(t) ≤ d_1(t) + P(raw graph disconnected or no loop by t).
```
The lower bound is projection, and the upper bound follows by conditioning on the schedule and averaging; schedules determine the permutation in both comparisons.

## 2. The raw graph is good just after the cutoff scale

Fix ε>0 and t=ceil((1+ε)T_n log n). Write p_{ij}=max(i,j)^{α−1}/N for a distinct unordered pair; the same expression with i=j gives the loop probability at j. For a cut S, 1≤s=|S|≤n/2, let q(S)=∑_{i∈S,j∉S}p_{ij}. Its probability of receiving no edge is (1−q(S))^t≤exp(−t q(S)).

If α≤1 then p_{ij}≥n^{α−1}/N=1/(nT_n) on all distinct pairs. Hence T_n q(S)≥s(1−s/n).

If α>1, the probability that i is touched, counting a loop once, is
```
q_i = [i^α + ∑_{j=i+1}^n j^{α−1}]/N.
```
The numerator decreases with i when α≤1 and increases with i when α≥1, as follows by subtracting adjacent terms: q_i−q_{i+1}=i(i^{α−1}−(i+1)^{α−1})/N. In the present case its minimum is q_1=1/T_n. Every pair probability, including loops, is at most C_α/(nT_n) for a constant independent of n: the sum ∑_{j=1}^n j^{α−1} dominates a fixed positive multiple of n^α, by its last half. Subtracting internal pairs twice and loops once from ∑_{i∈S}q_i gives T_n q(S)≥s−C_α s²/n.

Thus in both cases there is C>0 such that T_n q(S)≥s(1−Cs/n). Choose a constant η∈(0,1/2) so small that (1+ε)(1−Cη)≥1+ε/2. For all s≤η n a union bound gives overall failure probability at most ∑_{s≥1} n^s n^{−(1+ε/2)s}=o(1).

For η n≤s≤n/2, we have T_n q(S)≥c_α s for some c_α>0. For α≤1 this follows from the uniform lower bound. For α>1 at least n/4−1 outside vertices lie at index ≥n/4. Each of their pairs to S has weight at least c/(nT_n), because (n/4)^{α−1}/∑_{j=1}^n j^{α−1}≥4^{1−α}/n. This proves the large-cut bound for sufficiently large n. There are at most 2^n cuts, so the large-cut probability is at most 2^n exp(−(1+ε)c_αη n log n)=o(1). Every disconnected graph has an edge-free cut of size at most n/2, so connectivity holds with probability 1−o(1).

The per-step probability of a loop is (∑_j j^{α−1})/N, exactly 1/T_n for α≥1 and at least 1/T_n for α≤1 since every j^{α−1}≥n^{α−1}. The probability of no loop through t is therefore at most exp(−t/T_n)=o(1).

## 3. Finish with the known uncoloured cutoff

The precise uncoloured power-biased walk, with the same index-pair distribution and coincident identity moves, has cutoff T_n log n for every real α by Bate, Connor and Matheau-Raven, [Ann. Appl. Probab., §4](https://doi.org/10.1214/20-AAP1632), [accepted text, PDF p. 13](https://eprints.whiterose.ac.uk/166940/1/One_SidedTranspositionsV2.pdf#page=13). At floor((1−ε)T_n log n) projection yields the required distance tending to one. At ceil((1+ε)T_n log n) the uncoloured distance tends to zero and the preceding schedule estimate supplies the remaining o(1). This proves the full cutoff without deriving the biased coloured spectrum.

## Literature and scope check (2026-11-30 UTC)

Checked the university-deposited thesis around Conjecture 4.5.8, the journal-linked accepted version of the 2021 uncoloured theorem, and the latest located author revision (2024 v2) of Deng–Tan. The latter's arbitrary-r theorem is for α=0, and it separately retains the power-biased question. Search combinations included the exact title, authors, generalized symmetric or wreath-product model, power bias, and colour mixing by the transposition graph. No later exact solution or prior colour-transfer result at this full scale was found. The uncoloured theorem alone only gives the projected distance and lower bound; the substantive extra step is the uniform-colour schedule criterion and its cut/loop bound at the same scale. No priority certification is claimed.
