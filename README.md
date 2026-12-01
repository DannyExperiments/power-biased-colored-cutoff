# Cutoff for the power-biased colored one-sided transposition shuffle

[![Exact diagnostic](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/power-biased-colored-cutoff/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24722138-blue)](https://doi.org/10.5281/zenodo.24722138)

For every fixed real power bias and fixed cyclic color modulus, the colored one-sided transposition shuffle has total-variation cutoff at the time of its permutation projection. A connected transposition schedule with a loop gives exactly uniform colors conditional on that schedule. Cut estimates show that this occurs by the upper cutoff scale.

[Paper (PDF)](paper/main.pdf) · [Full proof](proof/PROOF.md) · [Original question](https://etheses.whiterose.ac.uk/id/eprint/28076/1/OMatheauRavenThesis.pdf#page=150) · [Literature audit](audits/LITERATURE.md)

## Explore the proof

![Illustrated proof example](figures/guide.gif)

A loop at vertex 1 supplies the first unit. Subtract that unit from the edge column to get the next unit. Continue along edges to build every unit over any cyclic color modulus.

[Open the interactive guide offline](figures/guide.html).

## Prior work and verification

Bate–Connor–Matheau-Raven compute the biased cutoff on permutations. Deng–Tan prove the unbiased cutoff on the full colored chain. The proof here lifts the biased permutation cutoff to the full chain.

This private candidate has been reviewed internally. The local Lean check covers propagation of available unit vectors from a marked loop along every path of an arbitrary graph. [Reproduction instructions](REPRODUCIBILITY.md) · [Evidence matrix](CLAIMS_EVIDENCE_MATRIX.md)
