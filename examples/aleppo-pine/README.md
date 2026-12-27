# Aleppo pine diversity

## What changes when larger groups receive more weight?

This example uses published summary measurements for 181 Aleppo pine seedlings in 20 post-fire groups. Each point represents a group. Observed heterozygosity (Ho) measures how frequently different alleles were observed together. Expected heterozygosity (He) is derived from allele frequencies.

![What changes when larger groups receive more weight?](results/figures/heterozygosity.png)

**Read the figure.** Thirteen groups have Ho above He. The equal-group averages are 0.4330 and 0.4093. Weighting the displayed group estimates by sample size gives 0.433630 and 0.410906. Neither average reconstructs the pooled estimator from individual genotypes. A departure from equality does not establish selection.

**Try it.** Find group 28 and compare its size with group 20. Which gets more weight under each rule? Why is 42b kept separate from 42?

Run the example with base R 4.5 from the repository root. No network access is required.

```bash
cd examples/aleppo-pine
Rscript --vanilla src/example.R
Rscript --vanilla tests/example.R
```

[Example data](data/) · [Result table](results/tables/heterozygosity.tsv) · [Code](src/example.R) · [Checks](tests/example.R)
