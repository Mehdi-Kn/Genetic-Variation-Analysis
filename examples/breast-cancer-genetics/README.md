# Breast cancer genetics · Do discovery signals replicate?

Among four selected variants, two had a stage II 95% interval entirely above an odds ratio of one. For rs4784227, the per-allele odds ratio was 1.19 in discovery and 1.30 in replication.

[Long et al., PLOS Genetics, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2891809/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Reproduce the study

From the repository root on macOS or Linux, run the following in a shell with Python 3.12 available.

```bash
cd examples/breast-cancer-genetics
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py
```

The verifier checks SHA-256 digests, rebuilds in a temporary directory without downloads, compares every result table with numeric tolerance and checks that PNG and SVG files render. To regenerate the working files in this directory, run `python run.py`.

## Inputs and provenance

[Data](data/) · [Input digests](inputs.json) · [Sources and usage terms](sources.json)

Table 2. Per-allele adjusted estimates, reported risk/reference allele order, rounded frequencies and counts. Stage III combined row excluded. The included tables contain published aggregate values. Check the counts against the linked papers before adapting the analysis to another cohort.

## 1. Which signals persist in independent data?

Read the reported allele order before comparing estimates. Reversing the effect allele in one study reverses the signed log odds ratio. Stage I and II are separate samples. The combined row reuses both and must stay outside the replication check.

For rs4784227 the stage I interval is 1.08–1.31 and stage II is 1.19–1.42. rs3829849 also clears the nominal screen. The other two intervals include one, which leaves uncertainty about the size of their associations. These four selected comparisons cannot establish genome-wide significance. An associated marker can track a nearby causal variant through linkage disequilibrium. An odds ratio of 1.30 means 30% higher odds per reported allele under the model. Absolute risk requires baseline information.

![Which signals persist in independent data?](results/figures/forest.png)

[Open scalable figure](results/figures/forest.svg)

## 2. Can summary statistics recover the joint result?

Approximate each standard error by dividing the log interval width by 3.92. Weight each log odds ratio by inverse squared standard error, average and exponentiate. This assumes independent stages and a common effect.

For rs4784227 the estimate is 1.249 versus the reported 1.23. Published limits are rounded. Stage I adjusted for age and two principal components and stage II for age. A weighted summary cannot reconstruct a participant-level regression exactly. Compare the published and reconstructed values across all four rows before attributing a difference to rounding alone.

![Can summary statistics recover the joint result?](results/figures/pooled.png)

[Open scalable figure](results/figures/pooled.svg)

## Result tables

[replication](results/tables/replication.tsv)

This educational reanalysis addresses a specific question using public data. It is separate from the original authors’ full analyses and is unsuitable for clinical decisions.
