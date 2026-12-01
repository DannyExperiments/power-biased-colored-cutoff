# Reproduce the checks

Run **python3 -IB verification/check.py** and compare stdout with receipts/finite.txt. From formalization, run **lean -DwarningAsError=true Supporting.lean** using the pinned version. Compare receipts/lean-axioms.txt. From paper, run **latexmk -pdf main.tex** with BibTeX. From the repository root, run **sha256sum --check SHA256SUMS.txt**.

The HTML guide opens directly in a browser. To regenerate the guide assets, run **python3 -B make_guide.py** from figures in an environment with Pillow.
